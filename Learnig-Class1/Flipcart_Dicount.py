m_price=15999

is_googlePay=True

if is_googlePay:
    discount=0.2*m_price
    print("Your discount is",discount)

else:
    discount=0.1*m_price
    print("Your discount is",discount)
