def rainfall_info(rainfall):
    months = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]
    total = sum(rainfall)
    average = total / 12
    max_value = max(rainfall)
    min_value = min(rainfall)
    max_month = months[rainfall.index(max_value)]
    min_month = months[rainfall.index(min_value)]
    return total, average, (max_value, max_month), (min_value, min_month)

rainfall = list(map(float, input().split()))
print(rainfall_info(rainfall))
