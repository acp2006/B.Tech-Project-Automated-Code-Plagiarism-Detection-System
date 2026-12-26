from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.models.models import User, Role, Permission, Submission, SimilarityResult, Defect, AIExplanation

class IUserRepository(ABC):
    @abstractmethod
    async def get_by_id(self, user_id: str) -> Optional[User]:
        pass

    @abstractmethod
    async def get_by_email(self, email: str) -> Optional[User]:
        pass

    @abstractmethod
    async def list_all(self, skip: int = 0, limit: int = 100) -> List[User]:
        pass

    @abstractmethod
    async def create(self, user: User) -> User:
        pass

    @abstractmethod
    async def update(self, user: User) -> User:
        pass

    @abstractmethod
    async def delete(self, user_id: str) -> bool:
        pass

class IRoleRepository(ABC):
    @abstractmethod
    async def get_by_name(self, name: str) -> Optional[Role]:
        pass

    @abstractmethod
    async def create(self, role: Role) -> Role:
        pass

    @abstractmethod
    async def list_all(self) -> List[Role]:
        pass

class IPermissionRepository(ABC):
    @abstractmethod
    async def get_by_name(self, name: str) -> Optional[Permission]:
        pass

    @abstractmethod
    async def create(self, permission: Permission) -> Permission:
        pass

class IBlacklistedTokenRepository(ABC):
    @abstractmethod
    async def blacklist_token(self, token: str) -> None:
        pass

    @abstractmethod
    async def is_token_blacklisted(self, token: str) -> bool:
        pass

class ISubmissionRepository(ABC):
    @abstractmethod
    async def get_by_id(self, submission_id: str) -> Optional[Submission]:
        pass

    @abstractmethod
    async def list_all(self, user_id: Optional[str] = None) -> List[Submission]:
        pass

    @abstractmethod
    async def create(self, submission: Submission) -> Submission:
        pass

    @abstractmethod
    async def update(self, submission: Submission) -> Submission:
        pass

class ISimilarityRepository(ABC):
    @abstractmethod
    async def create_similarity_record(self, result: SimilarityResult) -> SimilarityResult:
        pass

    @abstractmethod
    async def get_similarity_for_submission(self, submission_id: str) -> List[SimilarityResult]:
        pass

class IDefectRepository(ABC):
    @abstractmethod
    async def create_defect(self, defect: Defect) -> Defect:
        pass

    @abstractmethod
    async def get_defects_by_submission(self, submission_id: str) -> List[Defect]:
        pass

class IAIExplanationRepository(ABC):
    @abstractmethod
    async def create_explanation(self, explanation: AIExplanation) -> AIExplanation:
        pass

    @abstractmethod
    async def get_by_submission_id(self, submission_id: str) -> Optional[AIExplanation]:
        pass
