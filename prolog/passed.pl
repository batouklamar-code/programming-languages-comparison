student(hana, 85).
student(sara, 42).
student(noor, 73).
student(lina, 48).

passed(Name) :- student(Name, Score), Score >= 50.

% Query:  ?- findall(N, passed(N), L).    gives  L = [hana, noor].
