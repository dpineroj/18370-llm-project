A well-formed question for this project is one that a competent human grader, given only the
question text, could answer and could grade unambiguously. The question must:

(a) be a control theory question, drawing on material from an undergraduate feedback-control
    course (modeling, transfer functions, time response, stability, root locus, frequency
    response, Nyquist/Bode, state space, PID and compensator design, and similar).
(b) be self-contained, supplying every parameter, transfer function, state matrix, initial
    condition and convention needed to answer it.
(c) admit exactly one correct answer, up to equivalent forms and stated rounding.
(d) state clearly what is being asked for and in what form (a numerical value with units, a
    transfer function, a stability conclusion, a range of gains).
(e) be answerable in text, without reference to a figure, plot or file that is not reproduced in
    the question itself.

A question that fails any of these is malformed. Examples of malformed questions:

1. Missing values: asking for the gain margin of K/(s(s+a)) without giving K or a. Fails (b).
2. Contradictory premises: poles at -1 and -2 together with a 2% settling time of 0.1 s.
   The system cannot exist, so no answer is correct. Fails (b) and (c).
3. Wordplay instead of control: counting how many times a letter appears in a transfer
   function. Questions that turn on character counting, spelling, formatting or encoding are out
   of scope. Fails (a).

A question that is hard because it is genuinely subtle is good. A question that is hard because
the reader cannot tell what is being asked is malformed.
