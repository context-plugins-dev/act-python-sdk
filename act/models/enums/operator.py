from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Operator(str, Enum):
    CONTAINS = "Contains"
    STARTS_WITH = "StartsWith"
    ENDS_WITH = "EndsWith"
    EQUAL_TO = "EqualTo"
    NOT_EQUAL_TO = "NotEqualTo"
    GREATER_THAN = "GreaterThan"
    GREATER_THAN_EQUAL_TO = "GreaterThanEqualTo"
    LESS_THAN = "LessThan"
    LESS_THAN_EQUAL_TO = "LessThanEqualTo"
    BETWEEN = "Between"
    ON_OR_AFTER = "OnOrAfter"
    ON_OR_BEFORE = "OnOrBefore"
    WITHIN_LAST = "WithinLast"
    WITHIN_NEXT = "WithinNext"
    DOES_NOT_CONTAIN = "DoesNotContain"
    OLDER_THAN = "OlderThan"
    AFTER_NEXT = "AfterNext"
    MONTH_EQUALS = "MonthEquals"
    DAY_EQUALS = "DayEquals"
    YEAR_EQUALS = "YearEquals"
    MONTH_NOT_EQUALS = "MonthNotEquals"
    DAY_NOT_EQUALS = "DayNotEquals"
    YEAR_NOT_EQUALS = "YearNotEquals"
    MONTH_GREATER_THAN = "MonthGreaterThan"
    DAY_GREATER_THAN = "DayGreaterThan"
    YEAR_GREATER_THAN = "YearGreaterThan"
    MONTH_GREATER_THAN_EQUAL_TO = "MonthGreaterThanEqualTo"
    DAY_GREATER_THAN_EQUAL_TO = "DayGreaterThanEqualTo"
    YEAR_GREATER_THAN_EQUAL_TO = "YearGreaterThanEqualTo"
    MONTH_LESS_THAN = "MonthLessThan"
    DAY_LESS_THAN = "DayLessThan"
    YEAR_LESS_THAN = "YearLessThan"
    MONTH_LESS_THAN_EQUAL_TO = "MonthLessThanEqualTo"
    DAY_LESS_THAN_EQUAL_TO = "DayLessThanEqualTo"
    YEAR_LESS_THAN_EQUAL_TO = "YearLessThanEqualTo"
    CONTAINS_DATA = "ContainsData"
    DOES_NOT_CONTAIN_DATA = "DoesNotContainData"

    __str__ = str.__str__


OperatorOrStr: TypeAlias = Annotated[Operator | str, open_enum_validator(Operator)]
