"""Schemas for data/*.yml. Wrong types, unknown keys and missing
required fields are errors, so a typo fails CI instead of silently breaking
cards or filters on the site."""
from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, ConfigDict, HttpUrl, StrictBool, StrictStr, model_validator


class _Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, use_enum_values=True)


class Status(str, Enum):
    released = "released"
    beta = "beta"
    in_development = "in-development"


class Category(str, Enum):
    tool = "tool"            # end-user application / pipeline
    library = "library"      # importable package
    template = "template"    # boilerplate / starter repo
    infrastructure = "infrastructure"
    legacy = "legacy"


class Modality(str, Enum):
    general = "general"
    lightsheet = "lightsheet"
    llsm = "llsm"
    confocal = "confocal"
    histology = "histology"
    flim = "flim"
    sim = "sim"
    tracking = "tracking"
    hpc = "hpc"
    data = "data"


class Software(_Strict):
    name: StrictStr
    summary: StrictStr
    category: Category
    modality: list[Modality]
    status: Status
    repo: HttpUrl | None = None
    docs: HttpUrl | None = None
    licence: StrictStr | None = None
    public: StrictBool

    @model_validator(mode="after")
    def _wip_has_no_links(self):
        if self.status == Status.in_development.value and (self.repo or self.docs):
            raise ValueError(f"{self.name}: in-development entries are listed by name only (no links)")
        return self


class Team(str, Enum):
    core = "core"            # bioimage analysis / facility team
    management = "management"
    research = "research"    # BPI researchers
    partner = "partner"      # computing / collaborating partners


class Person(_Strict):
    name: StrictStr
    role: StrictStr
    team: Team
    focus: StrictStr | None = None
    profile: HttpUrl | None = None  # public profile URL
    consent: StrictBool             # agreed to be listed
    public: StrictBool

    @model_validator(mode="after")
    def _public_needs_consent(self):
        if self.public and not self.consent:
            raise ValueError(f"{self.name}: public entries need consent: true")
        return self


# data/<file>.yml -> model of each list item
SCHEMAS: dict[str, type[_Strict]] = {
    "software.yml": Software,
    "people.yml": Person,
}
