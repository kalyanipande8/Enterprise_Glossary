from enum import Enum

class PharmaDomain(Enum):
    REGULATORY = "Regulatory"
    CLINICAL = "Clinical"
    COMMERCIAL = "Commercial"
    MANUFACTURING = "Manufacturing"
    R_AND_D = "R&D"
    SUPPLY_CHAIN = "Supply Chain"
    PHARMACOVIGILANCE = "Pharmacovigilance"

    @classmethod
    def list_all(cls):
        return [domain.value for domain in cls]
