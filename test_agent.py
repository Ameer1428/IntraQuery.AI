from agent import run_agent

q1 = "How many paid leaves do employees get?"
ans1, src1 = run_agent(q1)

print("\nAnswer:", ans1)
print("Sources:", src1)

q2 = "What is artificial intelligence?"
ans2, src2 = run_agent(q2)

print("\nAnswer:", ans2)
print("Sources:", src2)