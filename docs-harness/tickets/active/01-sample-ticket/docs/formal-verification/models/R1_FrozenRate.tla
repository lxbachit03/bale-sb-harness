---- MODULE R1_FrozenRate ----
\* KHUNG MAU, chua phai mo hinh.
\* Quy tac 1 (business-rules.md): so USD cua giao dich da tao khong doi
\* khi Admin sua ty gia. Nguon: AC-29-02, FRD trang 90.
EXTENDS Naturals

VARIABLES
  rate,      \* ty gia hien tai trong Back Office
  saved      \* ty gia luu trong giao dich, 0 = chua co giao dich

vars == <<rate, saved>>

Init == rate = 1 /\ saved = 0

\* TODO: them hanh dong Checkout, AdminChangesRate va cac yeu to ben ngoai A, B.
Next == UNCHANGED vars

Spec == Init /\ [][Next]_vars

\* TODO: viet tinh chat FrozenRate, them no vao file .cfg,
\* roi tao mot loi co y de chac rang tinh chat nay co the that bai.
====
