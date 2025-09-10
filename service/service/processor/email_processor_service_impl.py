from datetime import datetime
from typing import List, Union

from service.domain.service.processor.email_processor_service import EmailProcessorService
from service.domain.service.processor.rule.dto.rule_definition import RuleDefinition
from service.infrastructure.registry.action_registry import ActionRegistry
from service.infrastructure.registry.condition_registry import ConditionRegistry
from service.infrastructure.repository.email_repository_impl import SQLiteEmailRepository
from service.service.collector.authentication.gmail_authentication import authenticate_gmail


class EmailProcessorServiceImpl(EmailProcessorService):
    """Rule engine that evaluates conditions and executes actions"""

    def __init__(self, rules: List[RuleDefinition]):
        self.gmail_service = authenticate_gmail()
        self.rules = rules
        self.db_repo = SQLiteEmailRepository()

    def _infer_data_type(self, field_value: Union[str, datetime]) -> str:
        """Infer condition type from field value"""
        if isinstance(field_value, str):
            return "string"
        elif isinstance(field_value, datetime):
            return "datetime"
        else:
            return "string"  # fallback for unsupported types

    def process(self) -> None:

        emails = self.db_repo.get_emails_collected_today()

        emails_ids_processed = []
        for email in emails:
            for rule in self.rules:
                results = []
                for condition in rule.conditions:

                    # Normalize field name ("Received Date" -> "received_date")
                    field_name = condition["field"].replace(" ", "_").lower()
                    field_value = getattr(email, field_name)

                    # Infer type
                    dtype = self._infer_data_type(field_value)

                    evaluator = ConditionRegistry.get(condition["predicate"], dtype)
                    results.append(evaluator.evaluate(field_value, condition["value"]))

                    #   Apply rule-level predicate (All / Any)
                    if (rule.predicate.lower() == "all" and all(results)) or \
                            (rule.predicate.lower() == "any" and any(results)):

                        for action in rule.actions:
                            if action.startswith("move:"):
                                email.target_label = action.split(":", 1)[1]
                                action_name = "move"
                            else:
                                action_name = action
                            handler = ActionRegistry.get(action_name)
                            handler.execute(email, self.gmail_service)
                            print(f"Executed action \"{action_name}\" for mail subject \"{email.subject}\"")
            emails_ids_processed.append(email.id)

        self.db_repo.mark_as_processed(emails_ids_processed)
        print(f"Processed {len(emails_ids_processed)} emails")