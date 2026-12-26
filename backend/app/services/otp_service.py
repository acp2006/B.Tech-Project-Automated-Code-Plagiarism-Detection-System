import secrets
import hashlib
from datetime import datetime, timezone, timedelta
from typing import Optional, Tuple
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.db.models import OTPRecordDB
from app.core.config import settings
from app.core.exceptions import AuthError, BadRequestError

class OTPService:
    """
    Cryptographically Secure Email OTP Management Service.
    Enforces 5-minute expiration, 5 max attempts, 60s resend cooldown, and SHA-256 hash storage.
    """

    @staticmethod
    def _hash_otp(otp: str) -> str:
        """Computes SHA-256 hash of the plaintext OTP string."""
        return hashlib.sha256(otp.encode('utf-8')).hexdigest()

    async def generate_and_store_otp(self, db: AsyncSession, email: str) -> str:
        """
        Generates a 6-digit random OTP, enforces 60s cooldown, invalidates old OTPs, and persists hash.
        """
        email = email.lower().strip()
        now = datetime.now(timezone.utc)

        # Fetch recent non-invalidated OTP to enforce 60s resend cooldown
        result = await db.execute(
            select(OTPRecordDB)
            .where(OTPRecordDB.email == email, OTPRecordDB.invalidated == False)
            .order_by(OTPRecordDB.created_at.desc())
        )
        recent_otp = result.scalars().first()

        if recent_otp:
            # Calculate time elapsed since creation
            elapsed = (now - recent_otp.created_at.replace(tzinfo=timezone.utc)).total_seconds()
            if elapsed < settings.OTP_RESEND_COOLDOWN_SECONDS:
                wait_remaining = int(settings.OTP_RESEND_COOLDOWN_SECONDS - elapsed)
                raise BadRequestError(detail=f"Please wait {wait_remaining} seconds before requesting a new OTP.")

            # Invalidate previous OTP
            recent_otp.invalidated = True

        # Generate cryptographically secure 6-digit OTP
        plaintext_otp = "".join(secrets.choice("0123456789") for _ in range(6))
        otp_hash = self._hash_otp(plaintext_otp)
        expires_at = now + timedelta(minutes=settings.OTP_EXPIRE_MINUTES)

        otp_record = OTPRecordDB(
            email=email,
            otp_hash=otp_hash,
            attempts=0,
            expires_at=expires_at,
            created_at=now,
            invalidated=False
        )
        db.add(otp_record)
        await db.flush()

        return plaintext_otp

    async def verify_otp(self, db: AsyncSession, email: str, otp: str) -> bool:
        """
        Validates OTP against active record; increments attempt counters and invalidates on 5 failed tries.
        """
        email = email.lower().strip()
        otp = otp.strip()
        now = datetime.now(timezone.utc)

        result = await db.execute(
            select(OTPRecordDB)
            .where(OTPRecordDB.email == email, OTPRecordDB.invalidated == False)
            .order_by(OTPRecordDB.created_at.desc())
        )
        record = result.scalars().first()

        if not record:
            raise AuthError(detail="No active OTP found. Please request a new verification OTP.")

        # Check expiration
        rec_expires = record.expires_at.replace(tzinfo=timezone.utc) if record.expires_at.tzinfo is None else record.expires_at
        if now > rec_expires:
            record.invalidated = True
            await db.flush()
            raise AuthError(detail="OTP code has expired (5 minute limit). Please request a new OTP.")

        # Check max attempts limit
        if record.attempts >= settings.OTP_MAX_ATTEMPTS:
            record.invalidated = True
            await db.flush()
            raise AuthError(detail="Maximum verification attempts exceeded. OTP invalidated. Request a new OTP.")

        # Verify hash match
        candidate_hash = self._hash_otp(otp)
        if candidate_hash != record.otp_hash:
            record.attempts += 1
            if record.attempts >= settings.OTP_MAX_ATTEMPTS:
                record.invalidated = True
                await db.flush()
                raise AuthError(detail="Maximum verification attempts exceeded (5/5). OTP invalidated. Request a new OTP.")
            await db.flush()
            remaining = settings.OTP_MAX_ATTEMPTS - record.attempts
            raise AuthError(detail=f"Invalid OTP code ({remaining} attempts remaining).")

        # OTP is valid -> invalidate to prevent replay attacks
        record.invalidated = True
        await db.flush()
        return True
