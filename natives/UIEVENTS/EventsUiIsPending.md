---
ns: UIEVENTS
confidence: rage.tools hash-proven
---
## EVENTS_UI_IS_PENDING

```c
// 0x9C0D08DD9812A586
BOOL EVENTS_UI_IS_PENDING(Hash channel);
```

Returns true if the UI event queue for the given channel hash has at least one pending message ready to be read with `EVENTS_UI_PEEK_MESSAGE`.

Tested in the game on build 1.0.2.1 from a script fiber:
- Passing an unused channel hash (`0xDEADBEEF`) returns `false` without faulting.
- Passing `joaat("CELLPHONE")` (`0xC44A10D7`) returns `true` whenever a phone UI action (focusing an app, selecting an item, exiting) is queued.
- Calling `EVENTS_UI_PEEK_MESSAGE` leaves `EVENTS_UI_IS_PENDING` returning `true`; calling `EVENTS_UI_POP_MESSAGE` drops it back to `false` once the last message is popped.

## Parameters
* **channel**: JOAAT hash of the UI event channel (for example `0xC44A10D7` for `"CELLPHONE"`).

## Return value
`true` if at least one UI event is queued on `channel`, `false` otherwise.

## Examples
Check whether the cellphone UI has a pending event

```cpp
constexpr Hash kCellphone = 0xC44A10D7u; // joaat("CELLPHONE")
if (UIEVENTS::EVENTS_UI_IS_PENDING(kCellphone)) {
    uint64_t msg[4] = {};
    if (UIEVENTS::EVENTS_UI_PEEK_MESSAGE(kCellphone, msg)) {
        // inspect msg[0..1]
    }
}
```

## Research
```json
{
 "rva": "0x044CC5C0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "hash identity: GTA VI hash = swapped+inverted rdr3 hash 0x67ED5A7963F2F722 (EVENTS_UI_IS_PENDING)"
}
```
