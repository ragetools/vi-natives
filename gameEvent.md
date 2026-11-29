# Game events

The events the game posts for scripts, the GTA VI counterpart of what FiveM exposes as `gameEventTriggered` in GTA V.
Build: xboxsx-930.

## How they work

- The engine keeps **nine event groups** (0 to 8). A script reads an event's payload with
  `GET_EVENT_DATA(group, index, buffer, size)`, where `group` and `index` come with the event the script receives.
- An event's public **id is the joaat hash of its name** (case-insensitive), for example
  `joaat("EVENT_PED_CREATED")` = `0x2BDD985F`.
- In group 0 every event class also has an internal **kind**, 0 to 700, that the engine turns into the public id
  through a table. That table is the list below: it holds every group 0 event of this build, whether or not anything
  posts it while you play.
- **Data size** is the most `GET_EVENT_DATA` copies for that event, read from the event class's copy routine. It is
  known only for events that were seen while the game ran.
- The ids that scripts pass to `_REGISTER_ENTITY_EVENT_HANDLER` are another set: tags each script names itself
  (`death`, `impact`...), not these events.

## Names

The executable holds no event names. Each name here is a string whose joaat equals the id.

- **Plain name:** the whole name was matched as one phrase or one word: a native name, a value name of the game's parser
  enums, or a dictionary word. Expected chance matches: well under one for the whole list.
- **≈:** `EVENT_` plus two words from a 4,000-word vocabulary. About 2 or 3 of these 25 could be coincidences.
- **Blank:** not found yet.

360 of 701 group 0 events are named.

## Group 0

| Kind | Id | Name | Seen live | Data size |
|---|---|---|---|---|
| 0 | `0xB8CA7AB5` | `EVENT_AI_INVALID` ≈ |  |  |
| 1 | `0x89F02B9A` | `EVENT_ACQUAINTANCE_PED_DISLIKE` |  |  |
| 2 | `0x19FBE63B` | `EVENT_ACQUAINTANCE_PED_HATE` |  |  |
| 3 | `0x95FCABC8` | `EVENT_ACQUAINTANCE_PED_LIKE` |  |  |
| 4 | `0xE7BDBBA5` | `EVENT_ACQUAINTANCE_PED_RESPECT` |  |  |
| 5 | `0x1E739F07` | `EVENT_ACQUAINTANCE_PED_WANTED` |  |  |
| 6 | `0x6761671F` | `EVENT_ACQUAINTANCE_PED_DISGUISE` |  |  |
| 7 | `0x7A39BCD6` | `EVENT_ACQUAINTANCE_PED_THIEF` |  |  |
| 8 | `0x585BFA9F` | `EVENT_AMBIENT_CONTENT` ≈ |  |  |
| 9 | `0x8464037C` | `EVENT_INTERACTION` |  |  |
| 10 | `0x490A6D76` | `EVENT_INTERACTION_ACTION` |  |  |
| 11 | `0x482D087A` | `EVENT_SHOCKING_PED_PLANTING_EXPLOSIVE` |  |  |
| 12 | `0x3FFBC15B` | `EVENT_SHOCKING_PLANTED_EXPLOSIVE` |  |  |
| 13 | `0xFDFCDD8C` | `EVENT_ANIMAL_DETECTED_PREY` |  |  |
| 14 | `0x5C1D9E3A` | `EVENT_ANIMAL_DETECTED_PREDATOR` |  |  |
| 15 | `0x55278F54` | `EVENT_ANIMAL_DETECTED_THREAT` |  |  |
| 16 | `0x22107C24` | `EVENT_ANIMAL_DETECTED_TRAIN` |  |  |
| 17 | `0x8D637C64` | `EVENT_ANIMAL_RESPONDED_TO_THREAT` |  |  |
| 18 | `0x52348D75` | `EVENT_ANIMAL_TAMING_CALLOUT` |  |  |
| 19 | `0x7EF1D354` | `EVENT_ANIMAL_PROVOKED` |  |  |
| 20 | `0x81174BE7` | `EVENT_CALM_HORSE` |  |  |
| 21 | `0x4E3837CD` | `EVENT_PLAYER_IN_CLOSE_PROXIMITY_TO_HORSE` |  |  |
| 22 | `0xEF5F96FC` | `EVENT_CALL_FOR_BACKUP` |  |  |
| 23 | `0x8B162B76` | `EVENT_CALL_FOR_COVER` |  |  |
| 24 | `0xD6704AEB` |  |  |  |
| 25 | `0x0ADCEADB` | `EVENT_CLIMB_LADDER_ON_ROUTE` |  |  |
| 26 | `0x5E935DEC` | `EVENT_CLIMB_NAVMESH_ON_ROUTE` |  |  |
| 27 | `0x18AC17CE` | `EVENT_COMBAT_TAUNT` |  |  |
| 28 | `0x0C3BCD61` | `EVENT_COMMUNICATE_EVENT` |  |  |
| 29 | `0x5C49FE85` | `EVENT_COP_CAR_BEING_STOLEN` |  |  |
| 30 | `0x72B20426` | `EVENT_CRIME_CONFIRMED` |  |  |
| 31 | `0xCE863CA3` | `EVENT_CRIME_REPORTED` |  |  |
| 32 | `0xC5AC88F7` | `EVENT_DAMAGE` |  |  |
| 33 | `0xAEEF7F93` | `EVENT_DEATH` |  |  |
| 34 | `0xDCE400E2` | `EVENT_DRAFT_ANIMAL_DETACHED_FROM_VEHICLE` |  |  |
| 35 | `0x1A6C0A46` | `EVENT_DRAGGED_OUT_CAR` |  |  |
| 36 | `0xEE54986F` | `EVENT_DUMMY_CONVERSION` |  |  |
| 37 | `0x42617404` | `EVENT_ENTITY_DISARMED` |  |  |
| 38 | `0x6AFC39AD` | `EVENT_ENTITY_HOGTIED` |  |  |
| 39 | `0x759AE323` | `EVENT_EXPLOSION` |  |  |
| 40 | `0xF7954F48` | `EVENT_EXPLOSION_HEARD` |  |  |
| 41 | `0x528A4C04` | `EVENT_FIRE_NEARBY` |  |  |
| 42 | `0x79F3063B` | `EVENT_FLUSH_TASKS` |  |  |
| 43 | `0x52E32D93` |  |  |  |
| 44 | `0x5D9A0C92` | `EVENT_GET_OUT_OF_WATER` |  |  |
| 45 | `0x74312E71` | `EVENT_GIVE_PED_TASK` |  |  |
| 46 | `0xE5D2FD49` | `EVENT_CLEAR_PED_TASKS` |  |  |
| 47 | `0x096906A2` | `EVENT_GUN_AIMED_AT` |  |  |
| 48 | `0x4578A51D` | `EVENT_HEADSHOT_BLOCKED_BY_HAT` |  |  |
| 49 | `0xEFFF65EE` | `EVENT_HELP_AMBIENT_FRIEND` |  |  |
| 50 | `0x15101E7B` | `EVENT_HOGTIED_ENTITY_PICKED_UP` |  |  |
| 51 | `0x2336D225` | `EVENT_INJURED_CRY_FOR_HELP` |  |  |
| 52 | `0xF00A0D83` | `EVENT_INJURED_RIDER` |  |  |
| 53 | `0xE4545337` | `EVENT_INJURED_DRIVER` |  |  |
| 54 | `0x1478EFD3` | `EVENT_INJURED_OWNER` |  |  |
| 55 | `0xA6A917B2` | `EVENT_CRIME_CRY_FOR_HELP` |  |  |
| 56 | `0x33F4E093` | `EVENT_IN_AIR` |  |  |
| 57 | `0x5BAEEBD0` | `EVENT_IN_WATER` |  |  |
| 58 | `0xAAB956CC` | `EVENT_KNOCKEDOUT` |  |  |
| 59 | `0xAA6D2DC0` | `EVENT_DOWNED` |  |  |
| 60 | `0xA25B08DF` | `EVENT_LASSO_DETACHED` |  |  |
| 61 | `0xDC649C5F` | `EVENT_LASSO_HIT` |  |  |
| 62 | `0x2286D516` | `EVENT_BOLAS_HIT` |  |  |
| 63 | `0xFEC2C77B` | `EVENT_LEADER_ENTERED_CAR_AS_DRIVER` |  |  |
| 64 | `0x9B29C3AA` | `EVENT_LEADER_ENTERED_COVER` |  |  |
| 65 | `0xFBE1BD43` | `EVENT_LEADER_EXITED_CAR_AS_DRIVER` |  |  |
| 66 | `0x498E3C84` | `EVENT_LEADER_HOLSTERED_WEAPON` |  |  |
| 67 | `0x46E90A03` | `EVENT_LEADER_LEFT_COVER` |  |  |
| 68 | `0xE3B83A2C` | `EVENT_LEADER_UNHOLSTERED_WEAPON` |  |  |
| 69 | `0x71B212BD` | `EVENT_MELEE_ACTION` |  |  |
| 70 | `0x3DAAE95B` | `EVENT_MOUNTED_COLLISION` |  |  |
| 71 | `0x1EF1314F` | `EVENT_MUST_LEAVE_BOAT` |  |  |
| 72 | `0x3C92FE30` | `EVENT_NEW_TASK` |  |  |
| 73 | `0x122B9F0B` | `EVENT_NONE` |  |  |
| 74 | `0xC941871B` | `EVENT_OBJECT_COLLISION` |  |  |
| 75 | `0x090A2CD5` | `EVENT_ON_FIRE` |  |  |
| 76 | `0xF1A5E555` | `EVENT_HITCHING_POST` |  |  |
| 77 | `0x9D8ECCC2` | `EVENT_HITCH_ANIMAL` |  |  |
| 78 | `0x817E147F` | `EVENT_CATCH_ITEM` |  |  |
| 79 | `0x71C874AC` | `EVENT_OPEN_DOOR` |  |  |
| 80 | `0x2DE2BE7E` | `EVENT_LOCKED_DOOR` |  |  |
| 81 | `0x599237A0` | `EVENT_BUILDING_ALARM` |  |  |
| 82 | `0xCB0F7744` |  |  |  |
| 83 | `0xCA3065D3` | `EVENT_VEHICLE_WAITING_ON_PED_TO_MOVE_AWAY` |  |  |
| 84 | `0x8E8CAFE1` | `EVENT_PED_COLLISION_WITH_PED` |  |  |
| 85 | `0xAB4087DA` | `EVENT_PED_COLLISION_WITH_PLAYER` |  |  |
| 86 | `0xCF6A7DF9` | `EVENT_PED_ENTERED_MY_VEHICLE` |  |  |
| 87 | `0x8F2C7B5D` | `EVENT_PED_JACKING_MY_VEHICLE` |  |  |
| 88 | `0x10767997` | `EVENT_PED_ON_VEHICLE_ROOF` |  |  |
| 89 | `0xA44CD273` | `EVENT_PERSCHAR_PED_SPAWNED` |  |  |
| 90 | `0xD7092502` | `EVENT_PICKUP_CARRIABLE` |  |  |
| 91 | `0x4086BF1A` | `EVENT_PLACE_CARRIABLE_ONTO_PARENT` |  |  |
| 92 | `0x6BFF0006` | `EVENT_PLAYER_ANTAGONIZED_PED` |  |  |
| 93 | `0x93B7032F` | `EVENT_PLAYER_ESCALATED_PED` |  |  |
| 94 | `0x12AB59DE` | `EVENT_PLAYER_GREETED_PED` |  |  |
| 95 | `0xDA67DA53` |  |  |  |
| 96 | `0x57EAE0F8` |  |  |  |
| 97 | `0x813399C8` | `EVENT_INTERACTION_TRANSITION` |  |  |
| 98 | `0x97A4BC9A` |  |  |  |
| 99 | `0x52AE9189` | `EVENT_PLAYER_PROMPT_TRIGGERED` |  |  |
| 100 | `0xDB08A9E2` |  |  |  |
| 101 | `0xB1C5FC59` | `EVENT_PLAYER_STRIPPED_WEAPON` |  |  |
| 102 | `0x12F893C4` | `EVENT_PLAYER_COLLISION_WITH_PED` |  |  |
| 103 | `0xB34C8368` | `EVENT_PLAYER_HAT_KNOCKED_OFF` |  |  |
| 104 | `0x1DB4E259` | `EVENT_PLAYER_HAT_REMOVED_AT_SHOP` |  |  |
| 105 | `0x790E0287` | `EVENT_PED_HAT_KNOCKED_OFF` |  |  |
| 106 | `0xFEE4159D` |  |  |  |
| 107 | `0x461B885F` | `EVENT_PLAYER_LOOK_FOCUS` |  |  |
| 108 | `0x9BB8CEB6` | `EVENT_PLAYER_MOUNT_WILD_HORSE` |  |  |
| 109 | `0x50A7F350` | `EVENT_PLAYER_ON_ROOFTOP` |  |  |
| 110 | `0x880C5B5C` | `EVENT_PLAYER_APPROACHED` |  |  |
| 111 | `0x18BCBD4D` | `EVENT_PLAYER_SIM_UPDATE` |  |  |
| 112 | `0x319BB142` | `EVENT_PLAYER_ROBBED_PED` |  |  |
| 113 | `0xC7894DF9` | `EVENT_POTENTIAL_BE_WALKED_INTO` |  |  |
| 114 | `0x26C4368E` | `EVENT_POTENTIAL_BLAST` |  |  |
| 115 | `0xE36E5C71` | `EVENT_POTENTIAL_GET_RUN_OVER` |  |  |
| 116 | `0xC619BE76` | `EVENT_POTENTIAL_WALK_INTO_FIRE` |  |  |
| 117 | `0x76DF39D5` | `EVENT_POTENTIAL_WALK_INTO_OBJECT` |  |  |
| 118 | `0x7C53B7B0` | `EVENT_POTENTIAL_WALK_INTO_VEHICLE` |  |  |
| 119 | `0xEE65D5C7` | `EVENT_PROVIDING_COVER` |  |  |
| 120 | `0x2AFDF363` | `EVENT_PULLED_FROM_MOUNT` |  |  |
| 121 | `0x14B1352F` | `EVENT_RAN_OVER_PED` | yes | 32 |
| 122 | `0xC2F56A5B` | `EVENT_REACTION_COMBAT_VICTORY` |  |  |
| 123 | `0x280860F0` | `EVENT_REACTION_INVESTIGATE_THREAT` |  |  |
| 124 | `0x8368EC21` | `EVENT_REVIVED` |  |  |
| 125 | `0x0F513B99` | `EVENT_SCRIPT_COMMAND` |  |  |
| 126 | `0xEC6681EB` | `EVENT_SHOCKING_AUDIBLE_REACTION` |  |  |
| 127 | `0x595145C4` | `EVENT_SHOCKING_BEAT_ALARMING` |  |  |
| 128 | `0xF5438B5B` | `EVENT_SHOCKING_BEAT_AMUSING` |  |  |
| 129 | `0x1E9F2A26` | `EVENT_SHOCKING_BEAT_DANGEROUS` |  |  |
| 130 | `0x0959CFC4` | `EVENT_SHOCKING_DISTURBANCE` |  |  |
| 131 | `0x040A3CCD` | `EVENT_SHOCKING_BEAT_DISTURBING` |  |  |
| 132 | `0xAE866A5F` |  |  |  |
| 133 | `0x53D527FA` |  |  |  |
| 134 | `0x67C4DE36` |  |  |  |
| 135 | `0x439CEBBB` |  |  |  |
| 136 | `0x8E706B71` | `EVENT_SHOCKING_BEAT_SURPRISING` |  |  |
| 137 | `0x1D8B1F8C` | `EVENT_SHOCKING_BEAT_TERRIFYING` |  |  |
| 138 | `0xE802558B` | `EVENT_SHOCKING_CAR_ALARM` |  |  |
| 139 | `0x32750C56` | `EVENT_SHOCKING_PURSUIT` |  |  |
| 140 | `0x7951C37A` | `EVENT_SHOCKING_CAR_CRASH` |  |  |
| 141 | `0x224795FB` |  |  |  |
| 142 | `0xB022B78E` | `EVENT_SHOCKING_BICYCLE_CRASH` |  |  |
| 143 | `0x89459A9E` | `EVENT_SHOCKING_BREACH_ATTEMPT` |  |  |
| 144 | `0xAD762E84` | `EVENT_SHOCKING_CAR_PILE_UP` |  |  |
| 145 | `0xF51F5F50` | `EVENT_SHOCKING_CAR_ON_CAR` |  |  |
| 146 | `0x46F90E68` | `EVENT_SHOCKING_CRIME_SCENE` |  |  |
| 147 | `0xE04009DC` | `EVENT_SHOCKING_DANGEROUS_ANIMAL` |  |  |
| 148 | `0x33D080D9` | `EVENT_SHOCKING_DEAD_BODY` |  |  |
| 149 | `0xD942C474` | `EVENT_SHOCKING_GUARD_DOG_BARKING` |  |  |
| 150 | `0xF5F1C51E` |  |  |  |
| 151 | `0x33FB6EA2` | `EVENT_SHOCKING_DOOR_BARGED_OPEN` |  |  |
| 152 | `0xD5E05F36` | `EVENT_SHOCKING_DOOR_BROKEN` |  |  |
| 153 | `0x6F129DD3` | `EVENT_SHOCKING_DRIVING_ON_PAVEMENT` |  |  |
| 154 | `0xE7D6243E` | `EVENT_SHOCKING_BICYCLE_ON_PAVEMENT` |  |  |
| 155 | `0x34EF1AA6` | `EVENT_SHOCKING_ENGINE_REVVED` |  |  |
| 156 | `0x36EF5D7E` | `EVENT_SHOCKING_ENTERED_INTERIOR` |  |  |
| 157 | `0x9AF69828` | `EVENT_SHOCKING_ENTITY_LASSOED` |  |  |
| 158 | `0xA0847427` | `EVENT_SHOCKING_ENTITY_HOGTIED` |  |  |
| 159 | `0x72C7FAD9` | `EVENT_SHOCKING_EQUIPPED_MASK` |  |  |
| 160 | `0x0CF2ED23` | `EVENT_SHOCKING_EXPLOSION` |  |  |
| 161 | `0x3900714D` | `EVENT_SHOCKING_FIRE` |  |  |
| 162 | `0xCF29CFED` | `EVENT_SHOCKING_FISHING_CAST` |  |  |
| 163 | `0x49862A93` | `EVENT_SHOCKING_FLEEING_PED` |  |  |
| 164 | `0x4BC7A356` | `EVENT_SHOCKING_FLEEING_VEHICLE` |  |  |
| 165 | `0xDCF8FE39` | `EVENT_SHOT_FIRED` |  |  |
| 166 | `0x639E9054` | `EVENT_SHOCKING_HELICOPTER_OVERHEAD` |  |  |
| 167 | `0x1DE0D741` | `EVENT_SHOCKING_PED_ENTERED_COVER` |  |  |
| 168 | `0x7D1C3621` | `EVENT_SHOCKING_PED_FALLING` |  |  |
| 169 | `0xF4B240AF` | `EVENT_SHOCKING_PED_JUMP` |  |  |
| 170 | `0x22826952` | `EVENT_SHOCKING_PLAYER_LAND` |  |  |
| 171 | `0x561A9F4D` | `EVENT_SHOCKING_PLAYER_CLIMB` |  |  |
| 172 | `0x633778E2` | `EVENT_SHOCKING_PED_KNOCKED_INTO_BY_PLAYER` |  |  |
| 173 | `0xAAF9BD68` | `EVENT_SHOCKING_PED_KNOCKED_OUT` |  |  |
| 174 | `0x68F31E63` | `EVENT_SHOCKING_PED_LEAPT_TO_TRANSPORT` |  |  |
| 175 | `0x09099FC1` | `EVENT_SHOCKING_HIJACKING` |  |  |
| 176 | `0x55FF7343` | `EVENT_SHOCKING_HORN_SOUNDED` |  |  |
| 177 | `0x0C2EF0EA` | `EVENT_SHOCKING_HORSE_REARED` |  |  |
| 178 | `0xEA11669E` | `EVENT_SHOCKING_HORSE_FLEE_FROM_PLAYER_PROMPT` |  |  |
| 179 | `0x35A71062` | `EVENT_SHOCKING_THROWN_FROM_HORSE` |  |  |
| 180 | `0x1783EAF6` | `EVENT_SHOCKING_IN_DANGEROUS_VEHICLE` |  |  |
| 181 | `0x5ECB6945` | `EVENT_SHOCKING_INJURED_PED` |  |  |
| 182 | `0x4CC64D01` | `EVENT_SHOCKING_LAW_ARRESTING_CRIMINAL` |  |  |
| 183 | `0x97A13220` | `EVENT_SHOCKING_LOCK_PICKED` |  |  |
| 184 | `0x5880CAFF` |  |  |  |
| 185 | `0x0517BD12` | `EVENT_SHOCKING_MAD_DRIVER` |  |  |
| 186 | `0x59A261EB` | `EVENT_SHOCKING_MAD_DRIVER_EXTREME` |  |  |
| 187 | `0x0519C95F` | `EVENT_SHOCKING_MAD_DRIVER_BICYCLE` |  |  |
| 188 | `0x73DBE22C` | `EVENT_SHOCKING_MELEE_FIGHT` |  |  |
| 189 | `0xBD536118` | `EVENT_SHOCKING_ITEM_STOLEN` |  |  |
| 190 | `0xDADC8A7D` |  |  |  |
| 191 | `0x47A1719B` | `EVENT_SHOCKING_MOUNT_STOLEN` |  |  |
| 192 | `0x5E0C91D2` | `EVENT_SHOCKING_MUGGING` |  |  |
| 193 | `0x97707C11` |  |  |  |
| 194 | `0x50D7A54B` |  |  |  |
| 195 | `0x8B8F7725` |  |  |  |
| 196 | `0x1FB3C4A0` | `EVENT_SHOCKING_MULTIKILL` |  |  |
| 197 | `0xB058C3DC` | `EVENT_SHOCKING_NON_VIOLENT_WEAPON_AIMED_AT` |  |  |
| 198 | `0xA0562A38` | `EVENT_SHOCKING_PAIN_VOCALIZATION` |  |  |
| 199 | `0xB1DF27FD` | `EVENT_SHOCKING_PED_RUN_OVER` |  |  |
| 200 | `0x5ED5CC56` | `EVENT_SHOCKING_PED_SCREAMED` |  |  |
| 201 | `0x1E2F0411` | `EVENT_SHOCKING_PED_SHOT` |  |  |
| 202 | `0xDD65ED41` | `EVENT_SHOCKING_PED_TIED_BY_BOLAS` |  |  |
| 203 | `0x26CA459A` | `EVENT_SHOCKING_PLANE_FLY_BY` |  |  |
| 204 | `0xDCB7F381` | `EVENT_SHOCKING_PLAYER_ARRIVAL` |  |  |
| 205 | `0xC0475B5F` | `EVENT_SHOCKING_PLAYER_GRIEFING` |  |  |
| 206 | `0x7C3979A2` | `EVENT_SHOCKING_PLAYER_RESTING` |  |  |
| 207 | `0x0FF7DE6D` | `EVENT_SHOCKING_PLAYER_RUNNING` |  |  |
| 208 | `0x8EF76F8E` | `EVENT_SHOCKING_PLAYER_CROUCHING` |  |  |
| 209 | `0x41AC85D6` | `EVENT_SHOCKING_PLAYER_PRONE` |  |  |
| 210 | `0xE51E8AE0` | `EVENT_SHOCKING_PLAYER_WITHIN_LOCKDOWN_REGION` |  |  |
| 211 | `0xC65DCDDE` | `EVENT_SHOCKING_POTENTIAL_BLAST` |  |  |
| 212 | `0x9AEB6443` | `EVENT_SHOCKING_PROPERTY_DAMAGE` |  |  |
| 213 | `0x8BB61173` | `EVENT_SHOCKING_REACTION_TEST_LOW` |  |  |
| 214 | `0x7C118863` | `EVENT_SHOCKING_REACTION_TEST_MEDIUM` |  |  |
| 215 | `0x5152FFF9` | `EVENT_SHOCKING_REACTION_TEST_HIGH` |  |  |
| 216 | `0x9CDBB3EE` | `EVENT_SHOCKING_RUNNING_STAMPEDE` |  |  |
| 217 | `0x0460F8F4` | `EVENT_SHOCKING_SEEN_CAR_STOLEN` |  |  |
| 218 | `0xAF16E7CE` | `EVENT_SHOCKING_SEEN_CONFRONTATION` |  |  |
| 219 | `0xCB6E929C` | `EVENT_SHOCKING_SEEN_GANG_FIGHT` |  |  |
| 220 | `0x73221D75` | `EVENT_SHOCKING_SEEN_INSULT` |  |  |
| 221 | `0xF5C6180C` | `EVENT_SHOCKING_SEEN_MELEE_ACTION` |  |  |
| 222 | `0x17A52FFA` | `EVENT_VEHICLE_BURNOUT` ≈ |  |  |
| 223 | `0x2CA3408A` | `EVENT_SHOCKING_INTERESTING_MELEE_FIGHT` |  |  |
| 224 | `0x7E523EEC` | `EVENT_SHOCKING_ABANDONED_VEHICLE` |  |  |
| 225 | `0xC1A3AC57` |  |  |  |
| 226 | `0x66A7602B` | `EVENT_SHOCKING_SEEN_PED_KILLED` |  |  |
| 227 | `0x68545E5E` | `EVENT_SHOCKING_SEEN_PED_LOOTED` |  |  |
| 228 | `0x87289455` | `EVENT_SHOCKING_SEEN_PED_ROBBED` |  |  |
| 229 | `0xCC1D4D67` | `EVENT_SHOCKING_SEEN_PED_INTIMIDATED` |  |  |
| 230 | `0x309B9784` | `EVENT_HOSTAGE_ACTION` ≈ |  |  |
| 231 | `0x60A9A21C` | `EVENT_SHOCKING_SEEN_VEHICLE_TOWED` |  |  |
| 232 | `0xEE97FCE0` |  |  |  |
| 233 | `0xA8EB49D9` | `EVENT_SHOCKING_SEEN_WEAPON_THREAT` |  |  |
| 234 | `0x8725BA7C` | `EVENT_SHOCKING_SUBMERGED_VEHICLE` |  |  |
| 235 | `0x79D537BA` | `EVENT_SHOCKING_WINDOW_SMASHED` |  |  |
| 236 | `0x0D2A24A2` | `EVENT_SHOCKING_SHOP_ROBBED` |  |  |
| 237 | `0xD010B1D3` | `EVENT_SHOCKING_SIREN` |  |  |
| 238 | `0x4E24D5C5` | `EVENT_SHOCKING_SPEECH` |  |  |
| 239 | `0xBC8B7ABE` | `EVENT_SHOCKING_STRANGE_OUTFIT` |  |  |
| 240 | `0x8822BA19` | `EVENT_SHOCKING_STUDIO_BOMB` |  |  |
| 241 | `0xEFA1A46A` | `EVENT_SHOCKING_TRAIN_WHISTLE` |  |  |
| 242 | `0x6985F269` | `EVENT_SHOCKING_TRESPASSING` |  |  |
| 243 | `0x08E59E4F` | `EVENT_SHOCKING_UNCONSCIOUS_PED` |  |  |
| 244 | `0xDE2EEE02` | `EVENT_SHOCKING_VISIBLE_REACTION` |  |  |
| 245 | `0x76C8628C` | `EVENT_SHOCKING_VISIBLE_WEAPON` |  |  |
| 246 | `0x1E6BE82C` | `EVENT_SHOCKING_VISIBLE_LIT_EXPLOSIVE` |  |  |
| 247 | `0x920F5EDC` | `EVENT_SHOCKING_WEAPON_DRAWN` |  |  |
| 248 | `0x188FF3BD` | `EVENT_SHOCKING_WITNESS_CALL_FOR_LAW` |  |  |
| 249 | `0xD8F0302C` | `EVENT_SHOCKING_WITNESS_REPORTING` |  |  |
| 250 | `0x825C9160` | `EVENT_SHOCKING_PED_DROPPED` |  |  |
| 251 | `0x869B8564` | `EVENT_SHOCKING_BAIT_DROPPED` |  |  |
| 252 | `0x956E93B5` | `EVENT_SHOCKING_PLAYER_DUEL` |  |  |
| 253 | `0xE770188C` | `EVENT_CRIME_WITNESSED` |  |  |
| 254 | `0xC3B89B1B` | `EVENT_POTENTIAL_CRIME` |  |  |
| 255 | `0xCC3D4DA0` | `EVENT_POTENTIAL_THREAT_APPROACHING` |  |  |
| 256 | `0x36BFB752` | `EVENT_ARMED_PED_APPROACHING` |  |  |
| 257 | `0x349C4D9F` | `EVENT_RIDER_DISMOUNTED` |  |  |
| 258 | `0x5E8AEDB5` |  |  |  |
| 259 | `0xA62B9EBA` | `EVENT_SHOT_FIRED_BULLET_IMPACT` |  |  |
| 260 | `0xBE4F7341` | `EVENT_SHOT_FIRED_WHIZZED_BY` |  |  |
| 261 | `0x911F4999` |  |  |  |
| 262 | `0xF2BDB4D3` | `EVENT_FRIENDLY_AIMED_AT` |  |  |
| 263 | `0x476EB02F` | `EVENT_SHOUT_BLOCKING_LOS` |  |  |
| 264 | `0xE4CBAC49` | `EVENT_SHOUT_TARGET_POSITION` |  |  |
| 265 | `0xD32F6C76` | `EVENT_STATIC_COUNT_REACHED_MAX` |  |  |
| 266 | `0xD8A57B9E` | `EVENT_STUCK_IN_AIR` |  |  |
| 267 | `0x6A2E9047` |  |  |  |
| 268 | `0x4FC5F7A9` |  |  |  |
| 269 | `0x687E3ABA` | `EVENT_UNIDENTIFIED_PED` |  |  |
| 270 | `0x3F844EF0` | `EVENT_VEHICLE_COLLISION` |  |  |
| 271 | `0xFAE8B02A` | `EVENT_VEHICLE_DAMAGE_WEAPON` |  |  |
| 272 | `0x935EEB9E` | `EVENT_VEHICLE_ON_FIRE` |  |  |
| 273 | `0xC12C246E` | `EVENT_WHISTLING_HEARD` |  |  |
| 274 | `0x2DEA4697` | `EVENT_DISTURBANCE` |  |  |
| 275 | `0x18010D37` | `EVENT_ENTITY_DAMAGED` | yes |  |
| 276 | `0xED53F1A6` | `EVENT_ENTITY_BROKEN` |  |  |
| 277 | `0x7FDA4C5A` | `EVENT_ENTITY_DESTROYED` |  |  |
| 278 | `0x2BDD985F` | `EVENT_PED_CREATED` | yes |  |
| 279 | `0x60F35A24` | `EVENT_PED_DESTROYED` |  |  |
| 280 | `0x90F48BEB` | `EVENT_VEHICLE_CREATED` | yes | 16 |
| 281 | `0xB69B22C7` | `EVENT_VEHICLE_DESTROYED` | yes | 16 |
| 282 | `0x81076D3B` | `EVENT_WITHIN_GUN_COMBAT_AREA` |  |  |
| 283 | `0xC6BC3DB5` | `EVENT_WITHIN_LAW_RESPONSE_AREA` |  |  |
| 284 | `0xBB10C8A0` | `EVENT_PLAYER_UNABLE_TO_ENTER_VEHICLE` |  |  |
| 285 | `0x7947C4E9` | `EVENT_SCENARIO_FORCE_ACTION` |  |  |
| 286 | `0xCF3B2D41` | `EVENT_STAT_VALUE_CHANGED` | yes | 24 |
| 287 | `0x68E996AB` |  |  |  |
| 288 | `0x0D2C1A3D` | `EVENT_STUNT_JUMP` |  |  |
| 289 | `0xF79F5B8B` | `EVENT_ENTITY_EXPLOSION` |  |  |
| 290 | `0xFF6E7EC0` | `EVENT_PLAYER_EXPLOSION` |  |  |
| 291 | `0x3337473C` |  |  |  |
| 292 | `0xBBDD84D5` |  |  |  |
| 293 | `0xFC687901` | `EVENT_TRANSITION_TO_HOGTIED` |  |  |
| 294 | `0x4B782E94` | `EVENT_HOGTIED` |  |  |
| 295 | `0x1F689142` | `EVENT_GET_UP` |  |  |
| 296 | `0xA5E4EAF7` | `EVENT_LOOT` |  |  |
| 297 | `0xA608435E` | `EVENT_LOOT_VALIDATION_FAIL` |  |  |
| 298 | `0x61C22F58` | `EVENT_LOOT_PLANT_START` |  |  |
| 299 | `0xC649563F` | `EVENT_MOUNT_REACTION` |  |  |
| 300 | `0xE472E75C` | `EVENT_SADDLE_TRANSFER` |  |  |
| 301 | `0x48061112` | `EVENT_CARRIABLE_UPDATE_CARRY_STATE` | yes | 68 |
| 302 | `0x40702B55` | `EVENT_INVENTORY_ITEM_PICKED_UP` |  |  |
| 303 | `0x59B9C9D6` | `EVENT_INVENTORY_ITEM_REMOVED` |  |  |
| 304 | `0x54772845` | `EVENT_BUCKED_OFF` |  |  |
| 305 | `0x61A674E4` | `EVENT_MOUNT_OVERSPURRED` |  |  |
| 306 | `0x043D3DFB` | `EVENT_START_CONVERSATION` |  |  |
| 307 | `0x627F9E9D` | `EVENT_STOP_CONVERSATION` |  |  |
| 308 | `0xDE1126F3` | `EVENT_MISS_INTENDED_TARGET` |  |  |
| 309 | `0x89AB08C3` | `EVENT_CALM_PED` |  |  |
| 310 | `0x4F1BB748` | `EVENT_PED_WHISTLE` |  |  |
| 311 | `0x57D685CA` | `EVENT_PLAYER_DEBUG_TELEPORTED` |  |  |
| 312 | `0xE201BC38` | `EVENT_HORSE_STARTED_BREAKING` |  |  |
| 313 | `0x0D078005` | `EVENT_HORSE_BROKEN` |  |  |
| 314 | `0xCA9EF433` | `EVENT_PICKUP_SPAWNED` |  |  |
| 315 | `0x8C8C49F3` | `EVENT_DEBUG_SETUP_CUTSCENE_WORLD_STATE` |  |  |
| 316 | `0xAE1E92AB` | `EVENT_WAIT_FOR_INTERACTION` |  |  |
| 317 | `0xDB3269D0` | `EVENT_CHALLENGE_REWARD` |  |  |
| 318 | `0x98D68310` | `EVENT_OBJECT_INTERACTION` |  |  |
| 319 | `0x5096DA63` | `EVENT_CONTAINER_INTERACTION` |  |  |
| 320 | `0x8CB61765` |  |  |  |
| 321 | `0x7D1EF05A` | `EVENT_ITEM_PROMPT_INFO_REQUEST` | yes | 28 |
| 322 | `0xDD49DDE5` | `EVENT_CARRIABLE_PROMPT_INFO_REQUEST` |  |  |
| 323 | `0x19C1F20F` | `EVENT_HEARD_DEAD_PED_COLLISION` |  |  |
| 324 | `0xD93DDEDA` | `EVENT_RECOVER_AFTER_KNOCKOUT` |  |  |
| 325 | `0x3114B476` | `EVENT_PRE_MELEE_KILL` |  |  |
| 326 | `0xBB1EEFDA` | `EVENT_SEEN_TERRIFIED_PED` |  |  |
| 327 | `0x5C9AF519` | `EVENT_REVIVE_ENTITY` |  |  |
| 328 | `0x6A5A17E5` | `EVENT_TRIGGERED_ANIMAL_WRITHE` |  |  |
| 329 | `0x62AE6A25` | `EVENT_PLAYER_HORSE_AGITATED_BY_ANIMAL` |  |  |
| 330 | `0x86EF65CE` | `EVENT_MOUNT_DAMAGED_BY_PLAYER` |  |  |
| 331 | `0x50870403` | `EVENT_CHALLENGE_GOAL_COMPLETE` | yes | 4 |
| 332 | `0x63813030` | `EVENT_CHALLENGE_GOAL_UPDATE` | yes | 4 |
| 333 | `0xC9AEA93D` |  |  |  |
| 334 | `0x9CC3EB89` |  | yes | 36 |
| 335 | `0xBE8D7BED` |  | yes | 36 |
| 336 | `0xBF113090` |  | yes | 40 |
| 337 | `0x3B4EC87D` |  |  |  |
| 338 | `0x2E49E9CC` |  | yes | 36 |
| 339 | `0x303F87BC` |  |  |  |
| 340 | `0xCFA15607` |  |  |  |
| 341 | `0x6F4D7AEA` |  | yes | 36 |
| 342 | `0x4492C506` | `EVENT_SHOCKING_PLAYER_REVIVED` |  |  |
| 343 | `0x522C988B` | `EVENT_SHOCKING_REACTION_TEST_ACTIVE_LOOK` |  |  |
| 344 | `0xFEF81BA0` | `EVENT_PROCEDURAL_REACTION` ≈ |  |  |
| 345 | `0xB6C5B407` | `EVENT_UNIT_TEST_SCENARIO_EXIT` |  |  |
| 346 | `0x571D4386` |  |  |  |
| 347 | `0xE98B1A80` |  |  |  |
| 348 | `0x7DCA20A5` |  |  |  |
| 349 | `0x4BD7CC32` | `EVENT_OWNED_ENTITY_INTERACTION` |  |  |
| 350 | `0x554909BF` |  |  |  |
| 351 | `0x9431D1D5` |  |  |  |
| 352 | `0x139B1DA7` |  |  |  |
| 353 | `0xD0CB2BCA` |  |  |  |
| 354 | `0xCD84C5BA` | `EVENT_ACQUAINTANCE_PED_SPOTTED` |  |  |
| 355 | `0x6C92E3EA` | `EVENT_REGION_CHANGED` | yes | 48 |
| 356 | `0xA7EFE1E9` |  |  |  |
| 357 | `0x80905CCC` |  |  |  |
| 358 | `0xF9B1C54F` |  |  |  |
| 359 | `0xF7AE048D` | `EVENT_OBJECTIVE_FINISHED` ≈ |  |  |
| 360 | `0x15DF19C7` | `EVENT_HOSTAGE_REGISTRATION` ≈ |  |  |
| 361 | `0x2E34B472` |  |  |  |
| 362 | `0xA3528279` |  |  |  |
| 363 | `0x0CBF0A11` |  |  |  |
| 364 | `0x779A3F48` |  |  |  |
| 365 | `0x3AF1DA4F` |  | yes | 1 |
| 366 | `0x7B419572` |  | yes | 12 |
| 367 | `0x60CBCDDD` |  | yes | 12 |
| 368 | `0xD9FD0488` |  |  |  |
| 369 | `0x10F9309A` | `EVENT_CONTENT_REGISTRATION` ≈ | yes |  |
| 370 | `0x90C49B4C` | `EVENT_CONTENT_VALIDATION` |  |  |
| 371 | `0x58FF10FF` |  |  |  |
| 372 | `0xA3971281` | `EVENT_BREACH_INTERIOR` |  |  |
| 373 | `0x63FBE022` | `EVENT_BREAKOUT` |  |  |
| 374 | `0xA07CB93C` |  |  |  |
| 375 | `0x4795D732` |  |  |  |
| 376 | `0x5B50F84E` | `EVENT_SCOPED` |  |  |
| 377 | `0x8C2C499B` |  |  |  |
| 378 | `0xE02CC975` |  |  |  |
| 379 | `0x22A29658` |  |  |  |
| 380 | `0x36D169E2` |  | yes | 36 |
| 381 | `0xE175C7F3` |  | yes | 12 |
| 382 | `0x9372AAF1` |  |  |  |
| 383 | `0xAC1C0965` |  |  |  |
| 384 | `0x011FD2CB` |  | yes | 72 |
| 385 | `0x497C129A` |  |  |  |
| 386 | `0x698750FF` |  |  |  |
| 387 | `0x9F07CEF0` |  |  |  |
| 388 | `0x8DEDEA2A` |  |  |  |
| 389 | `0x21487DDA` |  |  |  |
| 390 | `0x43C107C8` |  |  |  |
| 391 | `0xFB6EEAA5` |  |  |  |
| 392 | `0xED94DE91` |  |  |  |
| 393 | `0x5C646371` | `EVENT_GRAB_LOOT` |  |  |
| 394 | `0xB1C22F51` |  |  |  |
| 395 | `0x70B577E4` |  |  |  |
| 396 | `0xE5953DD5` |  |  |  |
| 397 | `0x8F6E91D9` | `EVENT_ITEM_DROPPED` |  |  |
| 398 | `0x5CC05A62` |  |  |  |
| 399 | `0x17C8F047` | `EVENT_JURISDICTION_CHANGED` ≈ | yes | 24 |
| 400 | `0x52429FB2` |  |  |  |
| 401 | `0x9844723D` | `EVENT_SHOCKING_LOOSE_ANIMAL` |  |  |
| 402 | `0x3FCAF384` |  |  |  |
| 403 | `0x5ED44289` |  |  |  |
| 404 | `0x8F24A4D1` |  |  |  |
| 405 | `0x96823AFA` |  |  |  |
| 406 | `0xAC66FAE3` |  |  |  |
| 407 | `0xB3A7BD9B` |  |  |  |
| 408 | `0x8D395147` |  |  |  |
| 409 | `0xA6EDAB79` |  |  |  |
| 410 | `0xB8D73B57` |  | yes | 64 |
| 411 | `0xA1DA51BC` |  | yes | 32 |
| 412 | `0x6C7DC087` | `EVENT_ELEVATOR_CALLED` ≈ |  |  |
| 413 | `0x9CD18948` |  | yes | 36 |
| 414 | `0x2DE8C945` |  | yes |  |
| 415 | `0x5EEA8E78` |  | yes | 28 |
| 416 | `0x049D8C51` |  |  |  |
| 417 | `0xC1387E18` | `EVENT_INCIDENT_STARTED` ≈ |  |  |
| 418 | `0xACF242B7` | `EVENT_INCIDENT_ENDED` ≈ |  |  |
| 419 | `0x6E06A321` |  |  |  |
| 420 | `0xDB24F0E3` |  |  |  |
| 421 | `0x1526F18A` |  |  |  |
| 422 | `0x38D5C031` |  | yes | 32 |
| 423 | `0xC57CC72D` | `EVENT_PED_ARRESTED` ≈ |  |  |
| 424 | `0x2008C319` |  | yes | 24 |
| 425 | `0x24372C02` |  |  |  |
| 426 | `0xA43FD9F3` |  |  |  |
| 427 | `0x64B61F83` |  |  |  |
| 428 | `0xE51A3817` |  |  |  |
| 429 | `0x7356265D` |  | yes |  |
| 430 | `0xE72CEF20` |  | yes | 28 |
| 431 | `0x60BFC3A8` | `EVENT_SHOCKING_BLOCKED_VEHICLE` |  |  |
| 432 | `0xDDD1CF6A` |  |  |  |
| 433 | `0x56FC0072` |  |  |  |
| 434 | `0x0C2CB16B` |  |  |  |
| 435 | `0xAC115686` |  |  |  |
| 436 | `0x5051BB62` |  |  |  |
| 437 | `0xF09DB975` | `EVENT_RESIST_ARREST` |  |  |
| 438 | `0x7A70DFA5` |  | yes | 8 |
| 439 | `0x63991843` |  | yes | 64 |
| 440 | `0x4C96AF8B` | `EVENT_SHOCKING_STRANGE_VEHICLE` |  |  |
| 441 | `0x8B67D2D0` |  |  |  |
| 442 | `0xEE454E37` |  |  |  |
| 443 | `0xB0F3DEC3` |  |  |  |
| 444 | `0xF4304FD9` |  |  |  |
| 445 | `0xF8DEC821` |  |  |  |
| 446 | `0x7D6FD320` | `EVENT_ENTITY_INTERACTION_EVENT` |  |  |
| 447 | `0x1090653E` |  |  |  |
| 448 | `0x64C81C85` |  |  |  |
| 449 | `0x6BF3258C` | `EVENT_SHOCKING_DANGEROUS_DRIVER` |  |  |
| 450 | `0xD99972FD` |  |  |  |
| 451 | `0x25002A41` |  |  |  |
| 452 | `0x54B1F427` |  |  |  |
| 453 | `0xA06AA928` | `EVENT_WANTED_DISABLED` ≈ |  |  |
| 454 | `0x55EC33AB` |  |  |  |
| 455 | `0x0D92AADC` |  |  |  |
| 456 | `0x676B80F0` |  |  |  |
| 457 | `0x74C3A8A2` |  |  |  |
| 458 | `0x12BED0FB` |  |  |  |
| 459 | `0x40C7F794` |  |  |  |
| 460 | `0xEA664B21` |  |  |  |
| 461 | `0x3474AEC1` |  |  |  |
| 462 | `0xF32375B0` |  |  |  |
| 463 | `0x3E0FFB38` |  |  |  |
| 464 | `0xF83FB07D` |  |  |  |
| 465 | `0xCFB470F1` |  |  |  |
| 466 | `0xA8406FEC` |  |  |  |
| 467 | `0x04EA8DBE` |  |  |  |
| 468 | `0xEE19AC7F` |  |  |  |
| 469 | `0xC7DCCC1F` |  |  |  |
| 470 | `0x63C96667` |  |  |  |
| 471 | `0xBA2EAD9B` |  |  |  |
| 472 | `0x27CDCBA2` |  |  |  |
| 473 | `0xA5B05406` |  | yes | 28 |
| 474 | `0xEFE76D6C` | `EVENT_IDX_PROFILE` ≈ |  |  |
| 475 | `0x03DFFBCB` |  |  |  |
| 476 | `0x983452C2` |  |  |  |
| 477 | `0x4E0B6561` |  |  |  |
| 478 | `0x1E4CF187` |  |  |  |
| 479 | `0x0D43A7F0` |  |  |  |
| 480 | `0x48EF1558` |  |  |  |
| 481 | `0xAC47288B` |  |  |  |
| 482 | `0x5F6EEA13` |  |  |  |
| 483 | `0x58D2A915` |  |  |  |
| 484 | `0x9DED4893` |  |  |  |
| 485 | `0x5A920BBE` |  |  |  |
| 486 | `0xB8D24740` |  |  |  |
| 487 | `0xE46465DF` | `EVENT_SHOCKING_PLAYER_DIRTY` |  |  |
| 488 | `0x1B595ACD` |  |  |  |
| 489 | `0xBFD61720` |  |  |  |
| 490 | `0x3F8791D5` |  |  |  |
| 491 | `0x8F6650A7` |  |  |  |
| 492 | `0x6BBC161C` |  |  |  |
| 493 | `0xF7F1E1F8` |  |  |  |
| 494 | `0xD5C18515` |  |  |  |
| 495 | `0xCDC9ABF1` |  |  |  |
| 496 | `0x4ED5A93F` |  |  |  |
| 497 | `0x93759703` |  |  |  |
| 498 | `0xC094AB61` |  |  |  |
| 499 | `0xA297E02D` |  |  |  |
| 500 | `0xA72F7F2D` |  |  |  |
| 501 | `0x7EF138D9` |  |  |  |
| 502 | `0x6C9EC58B` |  |  |  |
| 503 | `0x3547742C` |  |  |  |
| 504 | `0x16529F96` | `EVENT_SHOCKING_CORPSE_SHOT` |  |  |
| 505 | `0x4DA0D788` |  |  |  |
| 506 | `0x839F30DC` | `EVENT_SCRIPT_GUNSHOT` ≈ |  |  |
| 507 | `0xE53632F9` | `EVENT_VEHICLE_STUCK` |  |  |
| 508 | `0xB84BD81F` |  |  |  |
| 509 | `0xB5AF75B9` |  |  |  |
| 510 | `0x83F29732` |  |  |  |
| 511 | `0x53E4EE60` |  |  |  |
| 512 | `0xA519F0D8` |  |  |  |
| 513 | `0x7B47E707` |  |  |  |
| 514 | `0xC9E0DA23` |  |  |  |
| 515 | `0xE343E90D` |  | yes | 28 |
| 516 | `0x7BD5E3E8` |  |  |  |
| 517 | `0x63F18827` |  |  |  |
| 518 | `0xF4B1B438` | `EVENT_DISCOVERY_TRIGGERED` ≈ | yes | 12 |
| 519 | `0x145B0AE4` | `EVENT_LOCATION_DISCOVERED` ≈ | yes | 24 |
| 520 | `0x765E031E` | `EVENT_VEHICLE_RACING` ≈ |  |  |
| 521 | `0x2749BC4F` |  |  |  |
| 522 | `0x305E63AF` | `EVENT_SKIN_GRASS` ≈ |  |  |
| 523 | `0xBFA5A816` |  |  |  |
| 524 | `0xFD67E38C` |  | yes | 24 |
| 525 | `0x096CDB72` |  |  |  |
| 526 | `0x977E1E23` |  |  |  |
| 527 | `0x73B7E3A7` |  |  |  |
| 528 | `0x5001F396` |  |  |  |
| 529 | `0xC55C6435` |  |  |  |
| 530 | `0xA42899F1` |  |  |  |
| 531 | `0x63C22FA4` | `EVENT_INVESTIGATION_PROGRESS` ≈ |  |  |
| 532 | `0xEAFAB2A7` |  |  |  |
| 533 | `0x5B0E0B5F` |  |  |  |
| 534 | `0xE2B786D1` |  |  |  |
| 535 | `0x37339ADE` |  |  |  |
| 536 | `0x46648BE7` |  |  |  |
| 537 | `0x20141B3C` |  |  |  |
| 538 | `0x94C665A1` |  |  |  |
| 539 | `0x74A44E57` |  |  |  |
| 540 | `0xE2C8B626` |  |  |  |
| 541 | `0x33826E84` |  | yes | 40 |
| 542 | `0x6BED44FF` |  |  |  |
| 543 | `0x26F239C7` |  |  |  |
| 544 | `0x8E57E7CE` | `EVENT_OBJECT_DROP` ≈ |  |  |
| 545 | `0x1B5B1337` |  |  |  |
| 546 | `0xF9B39630` |  |  |  |
| 547 | `0x3FA5B274` | `EVENT_SHOCKING_WEAPON_HOLSTERED` |  |  |
| 548 | `0x2744B513` |  |  |  |
| 549 | `0xADD35FE1` | `EVENT_CLIMB_STARTED` |  |  |
| 550 | `0x909E231A` | `EVENT_CLIMB_ENDED` |  |  |
| 551 | `0x1BD74A45` |  |  |  |
| 552 | `0x48A680B5` |  |  |  |
| 553 | `0xBB4CE540` |  |  |  |
| 554 | `0x912BC317` |  |  |  |
| 555 | `0xC4BAB389` |  |  |  |
| 556 | `0x8E931B1C` |  |  |  |
| 557 | `0xE755A3E2` | `EVENT_EXPLOSION_INSTANCE` ≈ |  |  |
| 558 | `0x12479D95` |  |  |  |
| 559 | `0x6E578E97` |  |  |  |
| 560 | `0x59C60148` | `EVENT_SHOCKING_PLAYER_WHISTLE` |  |  |
| 561 | `0xAA32464D` |  | yes | 20 |
| 562 | `0x2A849217` |  |  |  |
| 563 | `0x017B17E8` |  |  |  |
| 564 | `0xC3A616B9` |  |  |  |
| 565 | `0x4A1218C3` |  |  |  |
| 566 | `0xF0799441` |  |  |  |
| 567 | `0x9C01B8E1` |  |  |  |
| 568 | `0x2E7C627D` |  |  |  |
| 569 | `0xA9CD6C1E` |  | yes | 80 |
| 570 | `0xD6FB0C0F` |  |  |  |
| 571 | `0xEBF87BE5` |  |  |  |
| 572 | `0x307709CB` |  |  |  |
| 573 | `0x78619768` |  |  |  |
| 574 | `0x73EFB9CC` |  |  |  |
| 575 | `0x6FA78D5B` |  |  |  |
| 576 | `0x0DFA57C7` |  |  |  |
| 577 | `0x5E23809A` |  |  |  |
| 578 | `0x756D6512` |  |  |  |
| 579 | `0x18DD7C0B` | `EVENT_CORPSE_DAMAGED` |  |  |
| 580 | `0xBCBCF948` |  |  |  |
| 581 | `0x39786405` |  |  |  |
| 582 | `0x762986F3` |  |  |  |
| 583 | `0x780FEB9E` |  |  |  |
| 584 | `0x49294F3A` |  |  |  |
| 585 | `0x12C1232C` | `EVENT_VEHICLE_RACE` ≈ |  |  |
| 586 | `0xF3327D59` |  |  |  |
| 587 | `0x1D91129F` |  |  |  |
| 588 | `0x76B782A4` |  |  |  |
| 589 | `0xF2679937` |  |  |  |
| 590 | `0xB8630819` |  |  |  |
| 591 | `0x05B8BD49` | `EVENT_SECURITY_ALARM` ≈ |  |  |
| 592 | `0x3ECC00E6` |  |  |  |
| 593 | `0xD11EC0A4` |  |  |  |
| 594 | `0x02C36B85` |  |  |  |
| 595 | `0xBD087CC5` |  |  |  |
| 596 | `0xCFFA467D` | `EVENT_SNAP_GUN` |  |  |
| 597 | `0x8679C886` |  |  |  |
| 598 | `0x7E585C97` |  |  |  |
| 599 | `0x74D8C3E4` |  |  |  |
| 600 | `0x3CEEC525` |  |  |  |
| 601 | `0x18CA89B4` |  |  |  |
| 602 | `0x7BEA8F83` |  |  |  |
| 603 | `0xAB5172AF` |  |  |  |
| 604 | `0xF1B52BF6` |  |  |  |
| 605 | `0x8766795C` |  |  |  |
| 606 | `0x7B2E2F16` |  |  |  |
| 607 | `0x98259AE4` |  |  |  |
| 608 | `0x51314453` |  |  |  |
| 609 | `0xB08824CC` | `EVENT_MEMORY` |  |  |
| 610 | `0xBED4EBAF` |  |  |  |
| 611 | `0xC2CA5611` |  |  |  |
| 612 | `0xA1E66399` |  |  |  |
| 613 | `0x543529F0` |  |  |  |
| 614 | `0xA20D99C3` |  |  |  |
| 615 | `0xF4765CBF` |  |  |  |
| 616 | `0x1DD2C213` |  |  |  |
| 617 | `0x183BE2B6` |  |  |  |
| 618 | `0x9844A6ED` |  | yes |  |
| 619 | `0x87C3D2B8` |  |  |  |
| 620 | `0xC6791F88` |  |  |  |
| 621 | `0x778CF587` |  |  |  |
| 622 | `0xE508597B` |  |  |  |
| 623 | `0x69992627` |  |  |  |
| 624 | `0xBB418E33` |  |  |  |
| 625 | `0x55EAFB38` |  |  |  |
| 626 | `0x66914BA9` |  |  |  |
| 627 | `0xC6DECCC0` |  |  |  |
| 628 | `0x050F67AB` | `EVENT_ANIMAL_INTERACTION` |  |  |
| 629 | `0x4F576AB3` |  |  |  |
| 630 | `0x33B43D96` | `EVENT_SHOCKING_PARACHUTE_OVERHEAD` |  |  |
| 631 | `0x95AB62FB` |  |  |  |
| 632 | `0x39956AB2` |  |  |  |
| 633 | `0x1CAE38BC` |  |  |  |
| 634 | `0x3777EBF8` |  | yes |  |
| 635 | `0xA8156A45` | `EVENT_ROPE_BREAK` |  |  |
| 636 | `0x8C556B87` |  |  |  |
| 637 | `0x00FFFB9C` |  |  |  |
| 638 | `0x493950FB` |  |  |  |
| 639 | `0x4BB996C6` |  |  |  |
| 640 | `0x63F44B94` |  |  |  |
| 641 | `0x7D74278A` |  |  |  |
| 642 | `0x44B661FE` |  |  |  |
| 643 | `0x1727972E` |  |  |  |
| 644 | `0x9C65CA4F` |  |  |  |
| 645 | `0x724EFCAF` | `EVENT_FORKLIFT_INTERACTION` |  |  |
| 646 | `0xE82C6C64` |  |  |  |
| 647 | `0xB9058390` |  |  |  |
| 648 | `0x28464C6C` |  |  |  |
| 649 | `0x1DAC8895` |  |  |  |
| 650 | `0xEE720342` |  |  |  |
| 651 | `0x9240210C` |  |  |  |
| 652 | `0xF98B9003` |  |  |  |
| 653 | `0x81DBB6FB` |  |  |  |
| 654 | `0x6BDB59D1` |  |  |  |
| 655 | `0x45442EE4` |  |  |  |
| 656 | `0xEE5A7689` |  |  |  |
| 657 | `0xAAB6D844` |  |  |  |
| 658 | `0x835337BC` |  |  |  |
| 659 | `0xC5C9B046` |  |  |  |
| 660 | `0xD9E44586` | `EVENT_SHOCKING_PANIC` |  |  |
| 661 | `0xAF094210` |  |  |  |
| 662 | `0xAAB92A05` |  |  |  |
| 663 | `0x0704AA90` |  |  |  |
| 664 | `0x6F043B43` |  |  |  |
| 665 | `0x0001EFF1` |  |  |  |
| 666 | `0xF4AA94F4` |  |  |  |
| 667 | `0x933B9CEF` |  |  |  |
| 668 | `0x47D0EAF7` |  | yes | 12 |
| 669 | `0xEA32C4DE` |  | yes | 12 |
| 670 | `0xDF401DEC` |  |  |  |
| 671 | `0xD09AB753` |  |  |  |
| 672 | `0xD4B2A287` |  | yes | 12 |
| 673 | `0xBD60F3D7` |  | yes | 12 |
| 674 | `0xF82545CD` |  |  |  |
| 675 | `0x8B0EFF64` |  |  |  |
| 676 | `0xD94E3A7C` |  |  |  |
| 677 | `0x20E9F7FE` |  |  |  |
| 678 | `0x2C45B3DD` |  |  |  |
| 679 | `0x23B526C7` |  |  |  |
| 680 | `0xDA36332E` |  |  |  |
| 681 | `0x205A2CCF` |  |  |  |
| 682 | `0x4CB002E0` |  |  |  |
| 683 | `0x5D040F2D` |  |  |  |
| 684 | `0x3F238D88` |  |  |  |
| 685 | `0xC7EC0F29` |  |  |  |
| 686 | `0x6878DFB1` |  |  |  |
| 687 | `0x269FE7AD` |  |  |  |
| 688 | `0x1677AFF1` |  |  |  |
| 689 | `0x766FC191` |  |  |  |
| 690 | `0xADAFC0C2` | `EVENT_SHOCKING_LIGHT_BROKEN` |  |  |
| 691 | `0x28FF617D` |  |  |  |
| 692 | `0xD35C85E8` |  |  |  |
| 693 | `0x714E0F47` |  |  |  |
| 694 | `0xDF4E12D8` | `EVENT_FLARE` |  |  |
| 695 | `0x2D135734` |  |  |  |
| 696 | `0xAD911590` |  |  |  |
| 697 | `0x975E6229` |  |  |  |
| 698 | `0xC98C79C2` |  |  |  |
| 699 | `0xC6BDA920` |  |  |  |
| 700 | `0x76E60211` |  |  |  |

## Other groups (seen live)

Groups 1 to 8 give the id directly. Only the events seen while the game ran are listed.

| Group | Id | Name | Data size |
|---|---|---|---|
| 4 | `0x46EF6BF4` |  | 432 |
| 4 | `0x484F7D53` |  | 432 |
| 4 | `0x4BE1E104` |  | 432 |
| 4 | `0x6180566C` |  | 432 |
| 4 | `0x785F275B` |  | 432 |
| 4 | `0x8E73BF7C` |  | 432 |
| 4 | `0xF1552858` |  | 432 |
| 5 | `0xB9E43EC4` |  | 8 |
| 8 | `0x77189B7D` |  | 8 |
