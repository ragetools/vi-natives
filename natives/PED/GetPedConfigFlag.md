---
ns: PED
confidence: verified-medium
---
## GET_PED_CONFIG_FLAG

```c
// 0x376D4AEC811ACEE7
BOOL GET_PED_CONFIG_FLAG(Ped ped, int flagId);
```

Checks if a config flag is set on a ped. See [SET_PED_CONFIG_FLAG](SetPedConfigFlag.md#config-flags) for the list of flags.

A change made with `SET_PED_CONFIG_FLAG` can be read back at once. On the player on foot, flags 4, 13, 22, 23 and 31 were on by default among the first 41.

## Parameters
* **ped**: The ped to check.
* **flagId**: Config flag ID, 0 to 1115.

## Return value
`true` if the flag is set. `false` if it is not, if the ID is out of range or if the entity is not a ped.

## Examples
Check if a ped can be talked to

```cpp
constexpr int PCF_DisableTalkTo = 98;

bool talkBlocked = PED::GET_PED_CONFIG_FLAG(ped, PCF_DisableTalkTo);
```

List all config flags that are set on the player

```cpp
constexpr int kConfigFlagCount = 1116;

Ped player = PLAYER::PLAYER_PED_ID();
std::vector<int> activeFlags;
for (int flag = 0; flag < kConfigFlagCount; ++flag) {
    if (PED::GET_PED_CONFIG_FLAG(player, flag)) {
        activeFlags.push_back(flag);
    }
}
```

## Research
```json
{
 "rva": "0x04BCC150",
 "calls": 263,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "hash identity: GTA VI hash = swapped+inverted gta5 hash 0x7EE53118C892B513 (GET_PED_CONFIG_FLAG)"
}
```
