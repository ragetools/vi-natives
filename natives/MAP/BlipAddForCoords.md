---
ns: MAP
confidence: verified-medium
---
## BLIP_ADD_FOR_COORDS

```c
// 0x09692FFDAAB262AC
Blip BLIP_ADD_FOR_COORDS(Hash blipHash, Vector3 coords);
```

Creates a map/minimap blip at the given world coordinates using the specified blip style hash and returns its blip handle.

Must be called from a game script context (a script fiber with a valid script blip manager); calling without a game script context faults on a null blip manager.

Tested in the game on build 1.0.2.1 from a script fiber:
- `BLIP_ADD_FOR_COORDS(0x63351D54, coords)` (`BLIP_STYLE_DEFAULT` / `1664425300`) returned a valid non-zero handle (`35585`), `DOES_BLIP_EXIST` returned `true`, and `GET_BLIP_COORDS` returned the exact coordinates passed in.
- Passing style hash `0` (`0x0`) also succeeded and returned a valid handle (`35331`) that passed `DOES_BLIP_EXIST` and removed cleanly with `REMOVE_BLIP`.

## Parameters
* **blipHash**: Blip style hash (for example `0x63351D54` / `1664425300` for default style, or `0`).
* **coords**: World coordinates where the blip is placed.

## Return value
A non-zero `Blip` handle on success, or `0` on failure.

## Examples
Create a blip at world coordinates and remove it later

```cpp
constexpr Hash kBlipStyleDefault = 0x63351D54u;
int blip = MAP::BLIP_ADD_FOR_COORDS(kBlipStyleDefault, Vector3{-2304.6f, -5472.6f, 8.5f});
if (MAP::DOES_BLIP_EXIST(blip)) {
    uint64_t handle = static_cast<uint32_t>(blip);
    MAP::REMOVE_BLIP(&handle);
}
```

## Research
```json
{
 "rva": "0x044BBFE0",
 "calls": 172,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "hash identity: GTA VI hash = swapped+inverted rdr3 hash 0x554D9D53F696D002 (BLIP_ADD_FOR_COORDS)"
}
```
