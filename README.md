# AUTOMATED CODE PLAGIARISM & STRUCTURAL DEFECT DETECTOR

An institutional source-code analysis platform for detecting structural plagiarism, analyzing code quality, and generating evidence-based reports for authorized academic personnel.

---

## Target Audience & Access Model

- **Authorized Users:** Faculty, HODs, Department Officials, Management, and System Administrators.
- **Access Restrictions:** **STUDENTS DO NOT HAVE ACCESS TO THIS PLATFORM.** Public self-registration is disabled. All accounts are provisioned exclusively by authorized administrators.

---

## Authentication & Account Activation Lifecycle

### Target Flow
```text
PUBLIC LANDING PAGE → LOGIN → ADMIN-CREATED ACCOUNT → FIRST LOGIN → EMAIL OTP → SET PASSWORD → DASHBOARD

Post Activation:
OFFICIAL EMAIL + PASSWORD → LOGIN → DASHBOARD
```

### Key Security Properties
1. **Admin Provisioning:** Administrators create accounts (`role`: `FACULTY`, `HOD`, `OFFICIAL`, `ADMIN`). Newly created accounts start with `status = "INVITED"`, `first_login = true`, and `email_verified = false`.
2. **First-Login Activation OTP:** An email containing a cryptographically generated 6-digit verification OTP is dispatched to the faculty member's official email address.
3. **OTP Security Parameters:**
   - **Storage:** Stored exclusively as SHA-256 hashes.
   - **Expiration:** 5-minute hard limit (`OTP_EXPIRE_MINUTES=5`).
   - **Max Attempts:** 5 failed attempts maximum (`OTP_MAX_ATTEMPTS=5`). Reaching the limit invalidates the code.
   - **Resend Cooldown:** 60-second minimum wait between resends (`OTP_RESEND_COOLDOWN_SECONDS=60`).
4. **Password Setup:** Upon valid OTP verification, the user defines their account password. Account status transitions to `status = "ACTIVE"`, `email_verified = true`, and `first_login = false`.
5. **Subsequent Logins:** Normal authentication requires only Official Email and Password. OTP is not required for routine logins.

---

## Email Provider Architecture

The platform uses an abstracted `EmailService` that supports SMTP email dispatch when configured or safe in-memory/log fallbacks during local development.

### Environment Configuration (`.env`)

```env
# Email & SMTP Settings
SMTP_HOST="smtp.university.edu"
SMTP_PORT=587
SMTP_USERNAME="auth-system@university.edu"
SMTP_PASSWORD="your-secure-smtp-password"
SMTP_FROM="noreply@academic-eval.edu"

# OTP Security Parameters
OTP_EXPIRE_MINUTES=5
OTP_MAX_ATTEMPTS=5
OTP_RESEND_COOLDOWN_SECONDS=60
```

---

## Technology Stack

- **Frontend:** React (Vite), TypeScript, Tailwind CSS, Lucide Icons.
- **Backend:** Python 3.10+, FastAPI, SQLAlchemy (Async ORM), SQLite / PostgreSQL.
- **Parsing & AST:** Tree-sitter (Multi-language parsing engine).
- **AI Integration:** Google Gemini API.
- **Testing:** Pytest, AnyIO, TypeScript Compiler (`tsc`).

---

## API Endpoints Overview

| Method | Endpoint | Description | Auth Required |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/v1/auth/admin/create-account` | Provision new faculty account & dispatch OTP | Admin |
| `POST` | `/api/v1/auth/activate/send-otp` | Request/resend activation OTP (enforces 60s cooldown) | Public |
| `POST` | `/api/v1/auth/activate/verify-otp` | Validate 6-digit OTP | Public |
| `POST` | `/api/v1/auth/activate/set-password` | Complete first-login password setup & activate account | Public |
| `POST` | `/api/v1/auth/login` | Standard OAuth2 Form Login | Public |
| `POST` | `/api/v1/auth/logout` | Revoke active JWT session | Authenticated |
| `GET` | `/api/v1/auth/me` | Fetch active user profile metadata | Authenticated |
| `POST` | `/api/v1/auth/refresh` | Exchange refresh token for new access token | Public |

---

## Testing & Verification

### Running Backend Tests
```bash
cd backend
.venv\Scripts\python -m pytest
```
*Result: 43/43 tests passing (100%).*

### Running Frontend Type Checking & Production Build
```bash
cd frontend
npx tsc --noEmit
npm run build
```
*Result: 0 type errors, clean Vite production build.*
