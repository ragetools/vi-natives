---
ns: MAP
confidence: verified-medium
---
## REMOVE_BLIP

```c
// 0xB8555AB50D3C3625
void REMOVE_BLIP(Any* blip);
```

Removes a blip and zeroes the 32-bit handle stored at `*blip`. The argument is a pointer to the handle, not the handle itself.

### How it works (from the game code)
The handler passes the pointer to 0x145E53300, which reads the handle from it, looks at the current script's context and removes the blip of type 0x10 with that handle: through the script's own blip manager when one exists, or through a separate removal routine when a flag in the script context (byte at +0x39F) is 1. The variable is set to 0 once the removal was issued (always when there is no manager or the context flag is 1; otherwise only when the manager reports success).

### Usage in scripts
Scripts call it as `if DoesBlipExist(blip) then RemoveBlip(blip) end` with the handle passed by reference, so the stored handle becomes 0 afterwards.

### Tested in the game
Must be called from a game script context (a console/resource call with no current game script context faults on a null script context). Tested on build 1.0.2.1 inside a script fiber:
- Passing a pointer to an 8-byte script cell initialized to `0xDEADBEEF00008B01` (valid blip handle `35585` in the low 32 bits) removed the blip and wrote `0xDEADBEEF00000000` back — confirming the native zeroes only the low 32 bits (`int`/`Blip`) and leaves the upper 32 bits untouched.
- `DOES_BLIP_EXIST(35585)` immediately returned `false` afterwards.
- Calling `REMOVE_BLIP` with a pointer to `0` completed safely without faulting.

## Parameters
* **blip**: Pointer to the blip handle. The low 32-bit handle is read from it and set to 0 after the blip is removed.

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
 "rva": "0x044C2080",
 "calls": 2197,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "hash identity: GTA VI hash = swapped+inverted rdr3 hash 0xF2C3C9DA47AAA54A (REMOVE_BLIP)"
}
```
