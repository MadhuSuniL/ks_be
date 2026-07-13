from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _


def validate_json(value):
    import json
    try:
        json.dumps(value)
    except (TypeError, ValueError):
        raise ValidationError(_("Must be a valid JSON"))
