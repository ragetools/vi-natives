---
ns: UIEVENTS
confidence: rage.tools hash-proven
---
## EVENTS_UI_POP_MESSAGE

```c
// 0x0B7137C67175DC96
void EVENTS_UI_POP_MESSAGE(Hash channel);
```

Removes the head message from the UI event queue for `channel`.

Tested in the game on build 1.0.2.1 with `joaat("CELLPHONE")` (`0xC44A10D7`): after confirming `EVENTS_UI_IS_PENDING` stayed `true` following `EVENTS_UI_PEEK_MESSAGE`, calling `EVENTS_UI_POP_MESSAGE` immediately dropped `EVENTS_UI_IS_PENDING` to `false` and caused a subsequent `EVENTS_UI_PEEK_MESSAGE` to return `false`.

Note: popping an event on an active built-in channel such as `CELLPHONE` prevents the game's own script from receiving that event.

## Parameters
* **channel**: JOAAT hash of the UI event channel (for example `0xC44A10D7` for `"CELLPHONE"`).

## Examples
Peek and consume a pending UI event

```cpp
constexpr Hash kCellphone = 0xC44A10D7u; // joaat("CELLPHONE")
while (UIEVENTS::EVENTS_UI_IS_PENDING(kCellphone)) {
    uint64_t buf[4] = {};
    if (UIEVENTS::EVENTS_UI_PEEK_MESSAGE(kCellphone, buf)) {
        // handle buf[0..1]
    }
    UIEVENTS::EVENTS_UI_POP_MESSAGE(kCellphone);
}
```

## Research
```json
{
 "rva": "0x044CCC00",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "hash identity: GTA VI hash = swapped+inverted rdr3 hash 0x8E8A2369F48EC839 (EVENTS_UI_POP_MESSAGE)"
}
```
