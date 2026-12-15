---
ns: PED
confidence: verified-medium
---
## SET_PED_MAX_TIME_IN_WATER

```c
// 0xF99DEEC2BC37AE96
void SET_PED_MAX_TIME_IN_WATER(Ped ped, float seconds);
```

Sets how many seconds the ped can stay in water before it drowns.

The ped keeps the limit until it is set again, so there is no need to set it every frame. `-1.0` restores the stock limit. To stop a ped from drowning, also set [SET_PED_MAX_TIME_UNDERWATER](SetPedMaxTimeUnderwater.md).

## Parameters
* **ped**: The ped to change.
* **seconds**: Time in water in seconds. `-1.0` restores the stock limit.

## Examples
Let the player dive without drowning, then restore the normal limits

```cpp
constexpr float kNoDrowning = 100000.0f;
constexpr float kStockLimit = -1.0f;

Ped ped = PLAYER::PLAYER_PED_ID();
PED::SET_PED_MAX_TIME_UNDERWATER(ped, kNoDrowning);
PED::SET_PED_MAX_TIME_IN_WATER(ped, kNoDrowning);

// later
PED::SET_PED_MAX_TIME_UNDERWATER(ped, kStockLimit);
PED::SET_PED_MAX_TIME_IN_WATER(ped, kStockLimit);
```

## Research
```json
{
 "rva": "0x04BD99C0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "hash identity: GTA VI hash = swapped+inverted gta5 hash 0x43C851690662113D (SET_PED_MAX_TIME_IN_WATER)"
}
```
