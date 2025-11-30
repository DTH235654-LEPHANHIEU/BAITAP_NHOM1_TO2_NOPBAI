def dem_ky_tu(chuoi):
    in_hoa = 0
    in_thuong = 0
    so = 0
    dac_biet = 0
    khoang_trang = 0
    nguyen_am = 0
    phu_am = 0
    nguyen_am_list = "aeiouAEIOU"

    for ky_tu in chuoi:
        if ky_tu.isupper():
            in_hoa += 1
        elif ky_tu.islower():
            in_thuong += 1
        elif ky_tu.isdigit():
            so += 1
        elif ky_tu.isspace():
            khoang_trang += 1
        elif ky_tu in nguyen_am_list:
            nguyen_am += 1
        else:
            dac_biet += 1

    phu_am = in_hoa + in_thuong - nguyen_am

    print("Số chữ in hoa:", in_hoa)
    print("Số chữ in thường:", in_thuong)
    print("Số chữ số:", so)
    print("Số ký tự đặc biệt:", dac_biet)
    print("Số khoảng trắng:", khoang_trang)
    print("Số nguyên âm:", nguyen_am)
    print("Số phụ âm:", phu_am)

s = input("Nhập chuỗi bất kì: ")
dem_ky_tu(s)