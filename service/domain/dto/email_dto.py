from dataclasses import dataclass

@dataclass
class EmailDTO:
    """Raw Data Transfer Object fetched from Gmail API"""
    id: str
    sender: str
    to: str
    cc: str
    subject: str
    sent_date: str
    received_date: str   # still RFC 2822 string
    snippet: str
