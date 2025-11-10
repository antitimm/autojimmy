import multiverse

GENERATOR_BASE = 'https://www.travellerworlds.com/'

class T5WorldBuilder:
    """
    Class to manage building URLs for www.travellerworlds.com from a multiverse.World

    See https://github.com/OjnoTheRed/T5-World-Builder for details.
    """

    def __init__(self, world: multiverse.World):
        self._hex = f"{world.hex().offsetX()}{world.hex().offsetY()}"
        self._sector = world.sectorName()
        self._name = world.name()
        self._uwp = world.uwp().string()
        self._tc = world.remarks().tradeCodes()
        self._eX = world.economics().string()
        self._cX = world.culture().string()
        self._pbg = world.pbg().string()
        self._worlds = world.numberOfSystemWorlds()
        self._bases = world.bases().string()
        self._travelZone = self._getZone(world.zone)
        self._nobz = world.nobilities().string()
        self._allegiance = world.allegiance().code()
        self._stellar = world.stellar().string()
        self._seed = f"{self._hex}{self._hex}" # Predictable seed based on hex, per Traveller Map
        self._place_nobles = 1
        # importance isn't currently exported by WorldInfo, so let T5_World_Builder handle it

    def _getZone(self, zone: multiverse.ZoneType) -> str:
        if zone is None:
            return ''
        return multiverse.zone.zoneTypeCode(zone)

    def generateURL(self) -> str:
        # Store parameters as list of tuples to allow duplicate 'tc' entries
        params = [
            ('sector', self._sector),
            ('hex', self._hex),
            ('name', self._name),
            ('uwp', self._uwp),
            ('eX', self._eX),
            ('cX', self._cX),
            ('pbg', self._pbg),
            ('worlds', str(self._worlds)),
            ('bases', self._bases),
            ('travelZone', self._travelZone),
            ('nobz', self._nobz),
            ('allegiance', self._allegiance),
            ('stellar', self._stellar),
            ('seed', self._seed),
            ('place_nobz', str(self._place_nobles))
        ]
        for tc in self._tc:
            params.append(('tc', multiverse.tradecodes.tradeCodeString(tc)))
        query_string = '&'.join(f'{key}={value}' for (key, value) in params if value)
        return f'{GENERATOR_BASE}?{query_string}'
