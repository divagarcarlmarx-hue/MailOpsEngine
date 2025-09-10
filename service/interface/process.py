from service.infrastructure.registry.action_registry import ActionRegistry
from service.infrastructure.registry.condition_registry import ConditionRegistry
from service.service.processor.email_processor_service_impl import EmailProcessorServiceImpl
from service.service.processor.rule.action.gmail.mark_read import GmailMarkAsReadAction
from service.service.processor.rule.action.gmail.mark_unread import GmailMarkAsUnreadAction
from service.service.processor.rule.action.gmail.move_message import GmailMoveMessageAction
from service.service.processor.rule.condition.date.date_greater_than import DateGreaterThanCondition
from service.service.processor.rule.condition.date.date_less_than import DateLessThanCondition
from service.service.processor.rule.condition.string.string_contains import StringContainsCondition
from service.service.processor.rule.condition.string.string_equals import StringEqualsCondition
from service.service.processor.rule.condition.string.string_not_contains import StringNotContainsCondition
from service.service.processor.rule.loader.json_rule_loader import JsonRuleLoader

def register_conditions():
    ConditionRegistry.register("contains", "string", StringContainsCondition)
    ConditionRegistry.register("equals", "string", StringEqualsCondition)
    ConditionRegistry.register("does not contains", "string", StringNotContainsCondition)
    ConditionRegistry.register("does not equals", "string", StringEqualsCondition)
    ConditionRegistry.register("is greater than", "datetime", DateGreaterThanCondition)
    ConditionRegistry.register("is less than", "datetime", DateLessThanCondition)

def register_actions():
    ActionRegistry.register("mark as read", GmailMarkAsReadAction)
    ActionRegistry.register("mark as unread", GmailMarkAsUnreadAction)
    ActionRegistry.register("move", GmailMoveMessageAction)

def register_conditions_actions_load_rules_run_processor():

    register_conditions()
    register_actions()

    rules = JsonRuleLoader().load_rules()

    processor_service = EmailProcessorServiceImpl(rules=rules)

    processor_service.process()


if __name__ == "__main__":

    register_conditions_actions_load_rules_run_processor()






