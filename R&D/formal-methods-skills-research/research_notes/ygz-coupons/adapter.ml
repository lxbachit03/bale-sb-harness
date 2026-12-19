let () =
  try
    while true do
      let line = read_line () in
      Scanf.sscanf line "%d %d %d %d" (fun pct u t cap ->
        let p = pct = 1 in
        Printf.printf "%d %d\n" (Receiver.norm p u) (Receiver.amount p u t cap))
    done
  with End_of_file -> ()
