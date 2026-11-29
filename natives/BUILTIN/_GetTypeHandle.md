---
ns: BUILTIN
confidence: rage.tools exe-behaviour-medium
---
## _GET_TYPE_HANDLE

```c
// 0xED16F67F17EC96DA
Any _GET_TYPE_HANDLE(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03DDF140",
 "calls": 5650,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "1 pointer cell -> 1 cell: reads the managed object's tagged pointer at +0x10 (tag 1 -> default) and returns that descriptor's +0x10; every call site is _0xED16(System.Object.GetType(p0)) boxed into a value type and hashed with ValueType.GetHashCode (a record's EqualityContract hash): Type -> RuntimeTypeHandle; sits beside SET_THIS_THREAD_PRIORITY and START_NEW_SCRIPT_WITH_NAME_HASH, no bracket"
}
```
