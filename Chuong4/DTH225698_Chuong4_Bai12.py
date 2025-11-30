def oscillate(a, b):
  step = 1
  value = a
  while True:
    yield value
    value += step
    if value > b or value < a:
      value *= -1
for n in oscillate(-3,5):
  print(n,end=" ")
print()