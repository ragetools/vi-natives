---
ns: UIEVENTS
confidence: rage.tools hash-proven
---
## EVENTS_UI_PEEK_MESSAGE

```c
// 0x0D8086C86FDC8EFC
BOOL EVENTS_UI_PEEK_MESSAGE(Hash channel, Any* outEvent);
```

Reads the head UI event from `channel` into `outEvent` without removing it from the queue. Call `EVENTS_UI_POP_MESSAGE` to consume the event once processed (or leave it for the game's own script to consume if you are only observing).

### Message layout
Tested in the game on build 1.0.2.1 with `joaat("CELLPHONE")` (`0xC44A10D7`) using a sentinel-filled `uint64_t[8]` buffer: on success the handler packs four 32-bit fields across the first two 8-byte cells and writes `0` to `buf[2]` (allocate at least 4 cells / 32 bytes to be safe):

| Offset | Type | Field | Observed values on `CELLPHONE` (`0xC44A10D7`) |
|---|---|---|---|
| `+0x00` (`buf[0]` low) | `uint32_t` | `eventType` | `0x984750E7` (`ITEM_FOCUSED`), `0xB841988C` (`ITEM_SELECTED`) |
| `+0x04` (`buf[0]` high) | `int32_t` | `itemIndex` | 0-based index of the highlighted or selected item |
| `+0x08` (`buf[1]` low) | `uint32_t` | `hashParam` | Action/app hash (e.g. `0x6EAF6B7D` `NEWS`, `0x728E4B44` `EXIT`, `0xE15DE0A1`, `0xDE4D21CB`, `0xC703DB5F`, `0xDAAF4950`) |
| `+0x0C` (`buf[1]` high) | `uint32_t` | `entryId` | Item/list entry hash (e.g. `0x2F365538`) or `0` |
| `+0x10` (`buf[2]`) | `uint64_t` | `reserved` | Written as `0` |

When no event is pending (or `channel` is unknown, such as `0xDEADBEEF`), the native returns `false` and leaves `outEvent` untouched.

## Parameters
* **channel**: JOAAT hash of the UI event channel (for example `0xC44A10D7` for `"CELLPHONE"`).
* **outEvent**: Pointer to a buffer of at least 4 script cells (32 bytes) that receives the event data.

## Return value
`true` if a pending event was written to `outEvent`, `false` if the channel queue is empty or invalid.

## Examples
Peek cellphone UI events without interfering with the game's phone script

```cpp
constexpr Hash kCellphone = 0xC44A10D7u; // joaat("CELLPHONE")
if (UIEVENTS::EVENTS_UI_IS_PENDING(kCellphone)) {
    uint64_t buf[4] = {};
    if (UIEVENTS::EVENTS_UI_PEEK_MESSAGE(kCellphone, buf)) {
        uint32_t eventType = static_cast<uint32_t>(buf[0] & 0xFFFFFFFFu);
        int32_t  itemIndex = static_cast<int32_t>(buf[0] >> 32);
        uint32_t hashParam = static_cast<uint32_t>(buf[1] & 0xFFFFFFFFu);
        uint32_t entryId   = static_cast<uint32_t>(buf[1] >> 32);
    }
}
```

## Research
```json
{
 "rva": "0x044CCBA0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "hash identity: GTA VI hash = swapped+inverted rdr3 hash 0x90237103F27F7937 (EVENTS_UI_PEEK_MESSAGE)"
}
```
