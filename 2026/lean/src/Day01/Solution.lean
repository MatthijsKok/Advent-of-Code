import Std.Data.HashMap

namespace Day01

-- def solvePart1 (ids : List Nat) : Nat := Id.run do
--   let mut counts : Std.HashMap Nat Nat := {}
--   for id in ids do
--     counts := counts.insert id (counts.getD id 0 + 1)
--   let ranked := counts.toList.mergeSort (fun a b => a.2 >= b.2)
--   return ((ranked.take 3).map Prod.fst).prod

def solvePart2 (_input : String) : Nat :=
  0  -- TODO: Implement part 2.

def solution : Nat × Nat :=
  let input := include_str "input.txt"
  let ids := input.lines.map (fun line => line.toNat!)

  let solvePart1 (ids : Std.Iter Nat) : Nat := Id.run do
    let mut counts : Std.HashMap Nat Nat := {}
    for id in ids do
      counts := counts.insert id (counts.getD id 0 + 1)
    let ranked := counts.toList.mergeSort (fun a b => a.2 >= b.2)
    return ((ranked.take 3).map Prod.fst).prod

  (solvePart1 ids, solvePart2 input)

end Day01
