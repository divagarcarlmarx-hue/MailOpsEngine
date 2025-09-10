from abc import abstractmethod, ABC
from typing import List

from service.domain.service.processor.rule.dto.rule_definition import RuleDefinition


class RuleLoader(ABC):
    """Loads rules from a JSON file and converts them into RuleDefinition objects"""

    @abstractmethod
    def load_rules(self) -> List[RuleDefinition]:
        pass