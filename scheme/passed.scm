; Works in Racket and Guile. In a minimal Scheme, load SRFI 1 for `filter`.
(define students '(("HANA" . 85) ("SARA" . 42) ("NOOR" . 73) ("LINA" . 48)))

(define (passed records)
  (map car
       (filter (lambda (r) (>= (cdr r) 50)) records)))

(display (passed students))   ; (HANA NOOR)
(newline)
