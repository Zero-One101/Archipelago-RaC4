from dataclasses import dataclass

@dataclass
class RegionData:
    DREADZONE_STATION   = "DreadZone Station"
    CATACROM_FOUR       = "Catacrom Four"
    SARATHOS            = "Sarathos"
    KRONOS              = "Kronos"
    SHAAR               = "Shaar"
    VALIX_BELT          = "The Valix Belt"
    ORXON               = "Orxon"
    TORVAL              = "Torval"
    STYGIA              = "Stygia"
    MARAXUS             = "Maraxus"
    GHOST_STATION       = "Ghost Station"
    BATTLEDOME          = "DreadZone Stations - Battledome"
    UNKNOWN             = "UNKNOWN"

PLANET_NAME_FROM_ID: dict[int, str] = {
    0x00: RegionData.DREADZONE_STATION,
    0x01: RegionData.CATACROM_FOUR,
    0x02: RegionData.UNKNOWN,
    0x03: RegionData.SARATHOS,
    0x04: RegionData.KRONOS,
    0x05: RegionData.SHAAR,
    0x06: RegionData.VALIX_BELT,
    0x07: RegionData.ORXON,
    0x08: RegionData.UNKNOWN,
    0x09: RegionData.TORVAL,
    0x0A: RegionData.STYGIA,
    0x0B: RegionData.UNKNOWN,
    0x0C: RegionData.MARAXUS,
    0x0D: RegionData.GHOST_STATION,
    0x0E: RegionData.BATTLEDOME
}