# calculate product
def list_product(lst):
    product = 1
    for num in lst:
        product *= num
    return product

# my list
nums = [2, 4, 16, 17]

# show result
print("Product of list items:", list_product(nums))