from functions.get_files_info import get_files_info

def run_test():
    print("Result for current directory:")
    test1 = get_files_info("calculator", ".")
    print(test1)
    
    print("Result for 'pkg' directory:")
    test2 = get_files_info("calculator", "pkg")
    print(test2)
    
    print("Result for '/bin' directory:")
    test3 = get_files_info("calculator", "/bin")
    print(test3)
    
    print("Result for '../' directory:")
    test4 = get_files_info("calculator", "../")
    print(test4)

if __name__ == "__main__":
    run_test()