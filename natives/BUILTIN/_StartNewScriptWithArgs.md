---
ns: BUILTIN
aliases: ["START_NEW_SCRIPT_WITH_ARGS"]
confidence: rage.tools exe-ghidra-medium
---
## _START_NEW_SCRIPT_WITH_ARGS

```c
// 0x5B66B36A0DF963D0
Hash _START_NEW_SCRIPT_WITH_ARGS(Any script, Any args);
```

## Parameters
* **script**:
* **args**:

## Return value

## Research
```json
{
 "rva": "0x03DDF3C0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "0x142098c60 takes a script-heap object and an args array, builds the start request and calls the script launcher, returning the new thread id; shared.cs uses it in the branch beside START_NEW_SCRIPT_WITH_NAME_HASH with new object[]{arg}",
 "estimate": "BUILTIN::START_NEW_SCRIPT_WITH_ARGS",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (script object, object[] args) -> thread id: 0x142098c60 takes a script-heap object as the script plus the args array; the script start helper uses it in the branch beside START_NEW_SCRIPT_WITH_NAME_HASH(hash, arg, stack, flag); GTA V name sorts in SET_THIS_THREAD_PRIORITY..START_NEW_SCRIPT_WITH_NAME_HASH and is untaken; count/stack cells are gone because the array carries them; ST"
}
```
