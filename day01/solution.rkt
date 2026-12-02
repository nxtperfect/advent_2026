#lang racket/base

(require racket/file)

(make-hash table)

;; read each line, if key in hash, increment value
;; if not in hash, create and add value of 1

(for ([line (file->lines "test_input.txt")])
  (displayln (string->number line))
  (if ()))
