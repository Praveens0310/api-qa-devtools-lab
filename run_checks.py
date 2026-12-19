from checks import check_api_contract, analyse_network, analyse_console, check_page
from fixtures import GOOD_HTML, BAD_HTML, NETWORK, CONSOLE
if __name__=="__main__":
    print("API contract:")
    for name,ok in check_api_contract(): print(f"  {'PASS' if ok else 'FAIL'} {name}")
    print("Network:",analyse_network(NETWORK))
    print("Console:",analyse_console(CONSOLE))
    print("Good page issues:",check_page(GOOD_HTML))
    print("Bad page issues:",check_page(BAD_HTML))
