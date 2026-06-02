# Arbitrary-Precision Safety

The verifier uses Python integer arithmetic. Python integers are arbitrary precision subject to available memory.

For this finite universe, the maximum absolute final value is:

```text
12624120
```

Its bit length is:

```text
24
```

The repository also includes a runtime guard that checks values greater than 2^64.
