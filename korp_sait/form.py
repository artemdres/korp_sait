from django import forms
from korp_sait.models import *


class forma_eventa(forms.ModelForm):
    class Meta:
        model=Event
        fields=["nazvanie", "data", "opesanie", "stimost" ]



