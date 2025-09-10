from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class EmailEntity:
    """Application-level entity representing persisted Email"""
    id: str
    sender: str
    to: str
    cc: str
    subject: str
    sent_date: datetime
    received_date: datetime
    snippet: str
    collected_date: datetime = field(default_factory=datetime.now)
