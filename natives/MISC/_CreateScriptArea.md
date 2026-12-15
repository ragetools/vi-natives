---
ns: MISC
confidence: verified-medium
---
## _CREATE_SCRIPT_AREA

```c
// 0x3B648C6FCA9BB8DD
Hash _CREATE_SCRIPT_AREA(int nameHash, Any* shape, Any p2);
```

Creates a script area from a shape. Use [_APPLY_PRESET_TO_SCRIPT_AREA](_ApplyPresetToScriptArea.md) to give the area [zone rules](../PLAYER/_IsPlayerTransientFlagSet.md#zone-rules), [_IS_POINT_IN_SCRIPT_AREA](_IsPointInScriptArea.md) to test a point and [_REMOVE_AREA](_RemoveArea.md) to remove it.

### Polygon

A polygon uses the same [script shape header](_AddShapeToScriptArea.md#the-shape-object) as the other shapes. Its type hash at class offset `0x18` is `0x149E6988`. The game copies the points, so the object only has to live for the call.

| Shape offset | Field |
|---|---|
| `0x00` | Pointer to the class record |
| `0x08` | Pointer to the script array of XY pairs |
| `0x10` | Base Z, float |
| `0x14` | Height, float |

The script array has a 32-bit count at `0x08`, a 32-bit byte stride at `0x10` and the first pair of floats at `0x28`. A packed XY pair has stride 8. Keep the shape fields starting at `shape + 8` aligned to 16 bytes.

## Parameters
* **nameHash**: Name hash for the new area. Use an unused key.
* **shape**: Script shape object. Its fields depend on the type hash.
* **p2**: Unknown. 0 works.

## Return value
The area ID. It is the same value as `nameHash`. Returns 0 when the shape is not valid.

## Examples
Create a five-corner area where the player cannot draw a weapon

```cpp
// joaat("my_test_area")
constexpr Hash kArea = 0xFA175998u;
// stock preset with zone rules 22 and 59
constexpr Hash kNoWeaponsPreset = 0xDEB49674u;

struct Point { float x, y; };
struct ClassRecord { uint64_t pad[3]; uint32_t typeHash; };
struct PointArray {
    uint64_t header;
    uint32_t count, pad0, stride, pad1[5];
    Point points[5];
};
struct Polygon { const ClassRecord* type; const PointArray* points; float baseZ, height; };
// shape + 8 must be aligned to 16 bytes
struct alignas(16) AlignedPolygon { uint64_t pad; Polygon shape; };

ClassRecord type{{}, 0x149E6988u};
PointArray points{0, 5, 0, sizeof(Point), {}, {
    {-4736.569f, -7329.1514f}, {-4764.4546f, -7391.532f}, {-4653.2334f, -7441.0176f},
    {-4623.831f, -7380.638f}, {-4682.55f, -7355.0527f}}};
AlignedPolygon polygon{0, {&type, &points, -1.7f, 10.0f}};

Hash area = MISC::_CREATE_SCRIPT_AREA(kArea, reinterpret_cast<Any*>(&polygon.shape), 0);
if (area) {
    MISC::_APPLY_PRESET_TO_SCRIPT_AREA(area, kNoWeaponsPreset);
    BOOL inside = MISC::_IS_POINT_IN_SCRIPT_AREA(area, Vector3{-4701.0f, -7377.1f, 3.3f});
}
```

Remove the area when you no longer need it

```cpp
MISC::_REMOVE_AREA(area);
```

## Research
```json
{
 "rva": "0x03C18BB0",
 "calls": 585,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(uint name/id, script shape object, unused) -> 143c20cf0: converts the script shape (143c1c5d0(obj,1)), allocates a 0xe0 area, +0x18 = shape, +0x10 = +0x14 = arg1, registers it (1417aaa90), returns the id at +0x14; scripts store it and pass it to _APPLY_PRESET_TO_SCRIPT_AREA and _ATTACH_SCRIPT_AREA_TO_ENTITY"
}
```
