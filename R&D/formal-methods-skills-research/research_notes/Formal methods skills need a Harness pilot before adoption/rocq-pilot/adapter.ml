(* Only the adapter is handwritten. Receiver.step owns all decisions.
   Codes are small natural numbers. Zero marks an absent scope or result. *)
module R = Receiver

let rec nat n =
  if n < 0 then invalid_arg "negative code"
  else if n = 0 then R.O else R.S (nat (n - 1))
let rec int = function R.O -> 0 | R.S n -> 1 + int n
let code = function R.Inactive -> 0 | R.Active -> 1 | R.Revoked -> 2 | R.Closed -> 3

let initial = R.{ task = nat 1; state = Inactive; epoch = O; action = O; target = O }

let command = function
  | [1; a; t] -> R.Grant (nat a, nat t)
  | [2] -> R.Revoke
  | [3] -> R.Close
  | [4; k; w] -> R.Issue (nat k, nat w)
  | tag :: j :: k :: w :: e :: a :: t :: tail ->
      let q = R.{job = nat j; ref = nat k; worker = nat w; version = nat e;
                 verb = nat a; site = nat t} in
      (match tag, tail with
       | 5, [] -> R.CheckOrder q
       | 6, [v] when v > 0 -> R.Submit (q, nat v)
       | _ -> invalid_arg "check or submit")
  | _ -> invalid_arg "command"

let rec rows = function
  | R.Nil -> ()
  | R.Cons (o, rest) ->
      rows rest;
      Printf.printf " %d %d %d %d %d %d" (int o.R.key) (int o.R.owner)
        (int o.R.stamp) (int o.R.op) (int o.R.dest)
        (match o.R.result with R.None -> 0 | R.Some n -> int n)

let rec loop a l =
  match read_line () with
  | exception End_of_file -> ()
  | line ->
      let words = List.map int_of_string (String.split_on_char ' ' (String.trim line)) in
      if words = [0] then loop initial R.Nil
      else
        let R.Pair (R.Pair (ok, next), updated) = R.step a l (command words) in
        Printf.printf "%d %d %d %d %d %d" (if ok = R.True then 1 else 0)
          (int next.task) (code next.state) (int next.epoch)
          (int next.action) (int next.target);
        rows updated;
        print_newline ();
        loop next updated

let () = loop initial R.Nil
