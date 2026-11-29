
# Question 2: Fetch Decode Execute

## Objective
To understand the instruction execution cycle.

## Three Instructions

1. @2
2. D=A
3. @3

## Instruction Timing

| Instruction | Fetch | Decode | Execute |
|---|---|---|---|
| @2 | Cycle 1 | Cycle 1 | Cycle 1 |
| D=A | Cycle 2 | Cycle 2 | Cycle 2 |
| @3 | Cycle 3 | Cycle 3 | Cycle 3 |

## Explanation

1. Fetch:
   The CPU obtains the instruction from instruction memory.

2. Decode:
   The CPU identifies the instruction type,
   destination and required operation.

3. Execute:
   The CPU performs the operation and updates
   the appropriate register or memory.

In the Hack CPU, these are conceptual stages
within one instruction cycle, not three separate
pipeline clock cycles.

## Conclusion
The three instructions execute sequentially,
with one instruction completed per clock cycle.
