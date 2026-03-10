
#include <iostream>
using namespace std;
int main () {
    int num;
    cout << "Enter an integer: ";
    cin >> num;
    if (num % 2 == 0 && num % 3 == 0)
    { 
        cout << num << "is a multiple of both 2 and 3."<< endl;
    } else if (num % 2 == 0) {
        cout << num << "is a multiple of 2 only." << endl;
    } else if  (num % 3 == 0) {
        cout << num << "is a multiple of 3 only." << endl;
    } else {
        cout << num << " is neither a multiple of 2 nor 3." << endl;
    }
    return 0;
}