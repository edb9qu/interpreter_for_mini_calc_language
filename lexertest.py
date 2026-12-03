from lexer import Lexer 

valid_sources = [
    "rate1 = 40.5 * hours", #expected output: IDENT(rate1) @1:1 OP(=) @1:7 NUMBER(40.5) @1:9 OP(*) @1:14 IDENT(hours) @1:16 EOF
    "print(hello_world)", #expected output: IDENT(print) @1:1 DELIMITER(() @1:6 IDENT(hello_world) @1:7 DELIMITER()) @1:18 EOF
    "total cost =! staff * hours;", #expected output: IDENT(total) @1:1 IDENT(cost) @1:7 OP(=) @1:12 ERROR(!) @1:13 IDENT(staff) @1:15 OP(*) @1:21 IDENT(hours) @1:23 DELIMITER(;) @1:28 EOF
    "//while pizza is hot", #expected output: COMMENT(//while pizza is hot) @1:1 EOF
    "if value == max / 2"] #expected output: KEYWORD(if) @1:1 IDENT(value) @1:4 OP(==) @1:10 IDENT(max) @1:13 OP(/) @1:17 NUMBER(2) @1:19 EOF


malformed_sources = [
    "When are we meeting?", #expected output: IDENT(When) @1:1 IDENT(are) @1:6 IDENT(we) @1:10 IDENT(meeting) @1:13 ERROR(?) @1:20 EOF
    "Hey- that is @ a time I can't make!"] #expected output: IDENT(Hey) @1:1 OP(-) @1:4 IDENT(that) @1:6 IDENT(is) @1:11 ERROR(@) @1:14 IDENT(a) @1:16 IDENT(time) @1:18 IDENT(I) @1:23 IDENT(can) @1:25 ERROR(') @1:28 IDENT(t) @1:29 IDENT(make) @1:31 ERROR(!) @1:35 EOF


def test(sources):
    test_quanity = 0

    for lex in sources:
        lexer = Lexer(lex)
        tokens = lexer.scan_tokens()
        test_quanity += 1
        print("test no." + str(test_quanity))
        for token in tokens:
            print(token)


print("valid test")
test(valid_sources)

print("malformed test")
test(malformed_sources)


