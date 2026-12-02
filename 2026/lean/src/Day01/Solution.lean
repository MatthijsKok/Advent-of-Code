import Std.Data.HashMap

namespace Day01

def buildBag {IdIter : Type} [ForIn Id IdIter Nat] (ids : IdIter) : List (Prod Nat Nat) := Id.run do
  let mut counts : Std.HashMap Nat Nat := {}
  for id in ids do
    counts := counts.insert id (counts.getD id 0 + 1)
  return counts.toList

def solvePart1 {Ids : Type} [ForIn Id Ids Nat] (ids : Ids) : Nat := Id.run do
  let ranked := (buildBag ids).mergeSort (fun a b => a.2 >= b.2)
  return ((ranked.take 3).map Prod.fst).prod

def solvePart2 {Ids : Type} [ForIn Id Ids Nat] (ids : Ids) : Nat := Id.run do
  let ranked := (buildBag ids).mergeSort (fun a b => a.2 <= b.2)
  return ((ranked.take 3).map Prod.fst).prod

def solution : Nat × Nat :=
  let input := include_str "input.txt"
  let ids := input.lines.map (fun line => line.toNat!)
  (solvePart1 ids, solvePart2 ids)

end Day01
