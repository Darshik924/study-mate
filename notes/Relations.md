## Introduction to Relations

Welcome to NoteFuse AI academic tutoring notes. Based strictly on the curriculum of NCERT Mathematics Class 11 and Class 12, this chapter explores the foundational concepts of **Relations**. A relation establishes a connection between elements of two or more sets, forming the backbone of advanced algebra, calculus, and function theory.

### Definition of a Relation

In set theory, a **Cartesian product** of two sets A and B, denoted by **A × B**, is the set of all ordered pairs (a, b) such that a ∈ A and b ∈ B.

A **relation R** from a non-empty set A to a non-empty set B is a subset of the Cartesian product **A × B**. Symbolically, **R ⊆ A × B**.

- If (a, b) ∈ R, we say that **a is related to b by R**, written as **a R b**.
- If (a, b) ∉ R, then a is not related to b.
- If set A has **m** elements and set B has **n** elements, then **A × B** has **m × n** elements. The total number of possible relations from A to B is **2^(mn)**.

When a relation is defined from a set A to itself, it is simply called a **relation on set A** (i.e., **R ⊆ A × A**).

### Domain, Codomain, and Range of a Relation

Let **R** be a relation from set A to set B.

- **Domain of R**: The set of all first elements of the ordered pairs in R.
  **Domain(R) = {a ∈ A : (a, b) ∈ R for some b ∈ B}**. Note that **Domain(R) ⊆ A**.
- **Codomain of R**: The entire set **B** is called the codomain of the relation R.
- **Range of R**: The set of all second elements of the ordered pairs in R.
  **Range(R) = {b ∈ B : (a, b) ∈ R for some a ∈ A}**. Note that **Range(R) ⊆ B**.

## Types of Relations

Relations on sets are classified into various types based on their properties. These are crucial for higher-level mathematics.

### Empty, Universal, and Identity Relations

- **Empty Relation**: A relation R in a set A is called an **empty relation** if no element of A is related to any element of A. That is, **R = Φ ⊆ A × A**.
- **Universal Relation**: A relation R in a set A is called a **universal relation** if each element of A is related to every element of A. That is, **R = A × A**.
- **Identity Relation**: A relation R in a set A is an **identity relation** if every element of A is related to itself only. That is, **R = {(a, a) : a ∈ A}**. In an identity relation, every element a ∈ A is related only to itself.

### Reflexive, Symmetric, Transitive, and Equivalence Relations

These four relations form the core of NCERT Class 12 Mathematics (Chapter 1). Let R be a relation on a set A.

| Type of Relation         | Defining Condition                                                                 | Description                                                               |
| ------------------------ | ---------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Reflexive Relation**   | **(a, a) ∈ R** for every **a ∈ A**                                                 | Every element must be related to itself.                                  |
| **Symmetric Relation**   | If **(a, b) ∈ R**, then **(b, a) ∈ R** for all **a, b ∈ A**                        | If a is related to b, then b must be related to a.                        |
| **Transitive Relation**  | If **(a, b) ∈ R** and **(b, c) ∈ R**, then **(a, c) ∈ R** for all **a, b, c ∈ A**  | If a is related to b, and b is related to c, then a must be related to c. |
| **Equivalence Relation** | A relation that is **reflexive**, **symmetric**, and **transitive** simultaneously | Divides a set into disjoint partitions.                                   |

### Equivalence Classes

Let R be an **equivalence relation** in a set A. For any element **a ∈ A**, the **equivalence class** containing a, denoted by **[a]** or **{a}**, is the subset of A containing all elements b such that b is related to a.

- **[a] = {b ∈ A : (a, b) ∈ R}**
- Equivalence classes are either identical or disjoint. They partition the set A into mutually exclusive subsets whose union is A.

## Functions as Special Relations

A **function** is a special type of relation. Let A and B be two non-empty sets. A relation **f** from A to B is said to be a function if every element of set A has one and only one image in set B.

- In terms of relations, **f ⊆ A × B** is a function if:
  1. For every **a ∈ A**, there exists **b ∈ B** such that **(a, b) ∈ f**.
  2. If **(a, b) ∈ f** and **(a, c) ∈ f**, then **b = c**.
- Every function is a relation, but **not every relation is a function**.

## Detailed Examples

### Example 1: Finding Domain and Range

Let set **A = {1, 2, 3, 4}**. Define a relation R on A by **R = {(x, y) : y = x + 1}**.

1. List the elements of R.
2. Find the domain, codomain, and range of R.

**Solution:**

- Given **A = {1, 2, 3, 4}** and **y = x + 1**.
- For x = 1, y = 2 -> (1, 2) ∈ R
- For x = 2, y = 3 -> (2, 3) ∈ R
- For x = 3, y = 4 -> (3, 4) ∈ R
- For x = 4, y = 5 -> since 5 ∉ A, (4, 5) ∉ R.

1. Therefore, **R = {(1, 2), (2, 3), (3, 4)}**.
2. **Domain(R) = {1, 2, 3}**
3. **Codomain(R) = A = {1, 2, 3, 4}**
4. **Range(R) = {2, 3, 4}**

### Example 2: Checking for Equivalence Relation

Let **Z** be the set of all integers. Define a relation R in Z by:
**R = {(a, b) : 2 divides (a - b)}**.
Show that R is an **equivalence relation**.

**Solution:**

1. **Reflexive**: For any integer **a ∈ Z**, we have **a - a = 0**. Since 2 divides 0 (as 0 = 2 × 0), **(a, a) ∈ R** for all a ∈ Z. Thus, R is **reflexive**.
2. **Symmetric**: Let **(a, b) ∈ R**. This means 2 divides (a - b). Therefore, **a - b = 2k** for some integer k.
   Multiplying by -1 gives **b - a = 2(-k)**, which means 2 divides (b - a). Thus, **(b, a) ∈ R**. Hence, R is **symmetric**.
3. **Transitive**: Let **(a, b) ∈ R** and **(b, c) ∈ R**. This implies that 2 divides (a - b) and 2 divides (b - c).
   So, **a - b = 2m** and **b - c = 2n** for some integers m and n.
   Adding both equations: **(a - b) + (b - c) = 2m + 2n** --> **a - c = 2(m + n)**.
   Since (m + n) is an integer, 2 divides (a - c). Thus, **(a, c) ∈ R**. Hence, R is **transitive**.

Since R is reflexive, symmetric, and transitive, it is an **equivalence relation**.

## Important Points

- An **identity relation** is always **reflexive**, but a **reflexive relation** is **not necessarily an identity relation** (because a reflexive relation can contain additional ordered pairs like (a, b)).
- The inverse of a relation R, denoted by **R^(-1)**, is defined as **R^(-1) = {(b, a) : (a, b) ∈ R}**.
- **Domain(R) = Range(R^(-1))** and **Range(R) = Domain(R^(-1))**.
- If a relation is symmetric, its inverse relation **R^(-1)** is equal to **R**.
- Universal and empty relations are sometimes called **trivial relations**.

## Common Mistakes to Avoid

- **Confusing Reflexive with Symmetric**: A reflexive relation requires **(a, a)** to be present for **every** element in the set. Checking only a few elements is a common error.
- **Misapplying Transitive Property**: To prove a relation is **not** transitive, you must find specific elements a, b, c where **(a, b) ∈ R** and **(b, c) ∈ R**, but **(a, c) ∉ R**. To prove it _is_ transitive, you must prove it universally, not just by testing one example.
- **Forgetting Set Boundaries**: When listing relations, always ensure that the elements of the ordered pairs belong strictly to the given set(s).
- **Confusing Codomain and Range**: The codomain is the entire target set B, whereas the range is only the subset of B that is actually mapped to by elements of A.

## Practice Questions

1. Let A = {1, 2, 3}. Write down the smallest equivalence relation on set A.
2. Check whether the relation R defined on the set of real numbers R as **R = {(a, b) : a ≤ b}** is reflexive, symmetric, or transitive.
3. If set A has 4 elements and set B has 3 elements, find the total number of relations from A to B.

## Quick Revision

- A relation R from set A to set B is a subset of **A × B**.
- Total relations from A of size m to B of size n = **2^(mn)**.
- **Domain(R)** is the set of all first coordinates; **Range(R)** is the set of all second coordinates.
- **Reflexive**: **(a, a) ∈ R** for all a ∈ A.
- **Symmetric**: If **(a, b) ∈ R**, then **(b, a) ∈ R**.
- **Transitive**: If **(a, b) ∈ R** and **(b, c) ∈ R**, then **(a, c) ∈ R**.
- **Equivalence Relation**: A relation that satisfies reflexive, symmetric, and transitive properties simultaneously.
- Equivalence classes partition a set into mutually disjoint subsets.
