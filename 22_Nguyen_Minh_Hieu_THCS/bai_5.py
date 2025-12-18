'''
Bài 5: Viết chương trình loại bỏ tất cả các phần tử trùng lặp trong một danh sách và
giữ nguyên thứ tự xuất hiện.
'''

n = int(input("Nhập độ dài list: "))
mt_list = []
for i in range(1, n + 1):
  mt_list.append(int(input("Nhập: ")))
def xoa_phan_tu_lap(mt_list):
  kt = set()
  result_list = [] 
  for i in mt_list:
    if i not in kt:
      kt.add(i)

      result_list = result_list + [i]    
  return result_list
ketqua = xoa_phan_tu_lap(mt_list)
print("Danh sách sau khi loại bỏ trùng:", ketqua)

