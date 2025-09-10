import json
import os
from typing import List

from service.domain.service.processor.rule.dto.rule_definition import RuleDefinition
from service.domain.service.processor.rule.loader.rule_loader import RuleLoader
from service.service.common.path_utils import BASE_DIR


class JsonRuleLoader(RuleLoader):
    """Loads rules from a JSON file and converts them into RuleDefinition objects"""

    def load_rules(self) -> List[RuleDefinition]:

        file_path = os.path.join(BASE_DIR, "rules.json")

        with open(file_path, "r") as f:
            data = json.load(f)

        rules = []
        for rule in data.get("rules", []):
            conditions = rule.get("conditions", [])
            predicate = rule.get("predicate", "All")
            actions = rule.get("actions", [])
            rules.append(RuleDefinition(conditions, predicate, actions))
        return rules
