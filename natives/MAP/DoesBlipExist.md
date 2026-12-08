---
ns: MAP
confidence: verified-medium
---
## DOES_BLIP_EXIST

```c
// 0xBF7F4C4E327D05E8
BOOL DOES_BLIP_EXIST(Blip blip);
```

Returns true if the given blip handle refers to a blip that still exists, false if it is 0 or the blip was never created or has been removed.

### How it works (from the game code)
Handle 0 returns false immediately, without touching any blip data. For a non-zero handle the native asks the current script's blip manager to find an entry of the blip type (0x10) with that handle, then confirms the handle still resolves in a second lookup; it returns true only if both succeed.

### Usage in scripts
Scripts always guard removal with it: store the handle, and when cleaning up, `if DoesBlipExist(blip) then RemoveBlip(blip) end`. The handle is typically set to 0 afterwards (RemoveBlip zeroes the variable it is given). Handles from GetBlipFromEntity are checked with it before use.

### Tested in the game
Must be called from a game script context (a console/resource call with no current game script context faults on a null blip manager). Tested on build 1.0.2.1 inside a script fiber:
- `DOES_BLIP_EXIST(0)` returned `false`.
- `DOES_BLIP_EXIST(0x12345678)` (invalid non-zero handle) safely returned `false` without faulting.
- `DOES_BLIP_EXIST(blip)` returned `true` for handles created by `BLIP_ADD_FOR_COORDS` (`35331`, `35585`), and returned `false` after `REMOVE_BLIP(&blip)`.

## Parameters
* **blip**: Blip handle, as returned by the blip creation natives or GetBlipFromEntity. 0 means no blip and always gives false.

## Return value
true if the blip exists, false otherwise (including for handle 0).

## Examples
Remove a blip only if it still exists

```lua
local blip = GetBlipFromEntity(entity)
if blip ~= 0 and DoesBlipExist(blip) then
    RemoveBlip(blip)
end
```

## Research
```json
{
 "rva": "0x044BDB20",
 "calls": 2644,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "hash identity: GTA VI hash = swapped+inverted rdr3 hash 0xCD82FA174080B3B1 (DOES_BLIP_EXIST)"
}
```
