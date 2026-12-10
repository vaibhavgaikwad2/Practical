"""Assignment 4: Gradient descent for y=(x+3)^2 starting at x=2."""
def gradient_descent(x=2.0, learning_rate=0.1, iterations=100, tolerance=1e-8):
    history=[]
    for step in range(iterations):
        y=(x+3)**2; grad=2*(x+3)
        history.append((step,x,y,grad))
        new_x=x-learning_rate*grad
        if abs(new_x-x)<tolerance: x=new_x; break
        x=new_x
    return x,(x+3)**2,history
if __name__=="__main__":
    lr=float(input("Learning rate (suggest 0.1): ") or "0.1")
    x,y,h=gradient_descent(2,lr)
    print("First iterations:")
    for row in h[:10]: print(f"step={row[0]:3d}, x={row[1]:.8f}, y={row[2]:.8f}, gradient={row[3]:.8f}")
    print(f"Minimum approximately at x={x:.8f}, y={y:.8f}")
    print("Expected exact minimum: x=-3, y=0")
