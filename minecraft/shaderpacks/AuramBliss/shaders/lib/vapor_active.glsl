#ifndef AURAM_VAPOR_ACTIVE_LIB
#define AURAM_VAPOR_ACTIVE_LIB

uniform bool auramVaporActive;
#ifdef AURAM_SHIP_FIELDS
uniform bool auramShipVaporActive;
#endif

bool vaporActive() {
    #ifdef AURAM_SHIP_FIELDS
        return auramVaporActive || auramShipVaporActive;
    #else
        return auramVaporActive;
    #endif
}
#endif
