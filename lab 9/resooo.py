
def parse_literal(literal):
    literal = literal.strip()
    sign = not literal.startswith("~")

    if not sign:
        literal = literal[1:]

    pred, args = literal.split("(")
    args = tuple(x.strip() for x in args.rstrip(")").split(","))

    return (sign, pred.strip(), args)


def parse_clause(clause):
    return frozenset(parse_literal(x) for x in clause.split(" OR "))


def substitute(clause, theta):
    result = set()

    for sign, pred, args in clause:
        new_args = tuple(theta.get(a, a) for a in args)
        result.add((sign, pred, new_args))

    return result


def unify(x, y, theta):
    if x == y:
        return theta

    if x.islower():
        theta[x] = y
        return theta

    if y.islower():
        theta[y] = x
        return theta

    return None


def resolve(c1, c2):
    resolvents = set()

    for l1 in c1:
        for l2 in c2:
            if l1[0] != l2[0] and l1[1] == l2[1] and len(l1[2]) == len(l2[2]):
                theta = {}

                for a, b in zip(l1[2], l2[2]):
                    theta = unify(a, b, theta)

                    if theta is None:
                        break

                if theta is not None:
                    s1 = substitute(c1, theta)
                    s2 = substitute(c2, theta)

                    new_l1 = (l1[0], l1[1], tuple(theta.get(a, a) for a in l1[2]))
                    new_l2 = (l2[0], l2[1], tuple(theta.get(a, a) for a in l2[2]))

                    r = (s1 - {new_l1}) | (s2 - {new_l2})
                    resolvents.add(frozenset(r))

    return resolvents


KB = []

n = int(input("Enter number of FOL statements in CNF: "))

for i in range(n):
    clause = input("Enter clause " + str(i + 1) + ": ")
    KB.append(parse_clause(clause))

query = input("Enter query: ")

negated_query = "~" + query
KB.append(parse_clause(negated_query))

print("\nKnowledge Base Initialized")
print("Negated Query:", negated_query)

while True:
    New = set()

    for i in range(len(KB)):
        for j in range(i + 1, len(KB)):
            R = resolve(KB[i], KB[j])
            New.update(R)

            if frozenset() in R:
                print("\nEmpty Clause Obtained (NIL)")
                print("Query Proved using Resolution")
                exit()

    new_clauses = New - set(KB)

    if not new_clauses:
        break

    KB.extend(new_clauses)

print("\nQuery Cannot Be Proved")
