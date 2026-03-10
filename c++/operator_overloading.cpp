#include <iostream>
using namespace std;

class Number {
    int value;

public:    
  // Constructor
  Number(int v = 0) {
    value = v;
  }
  // Operator overloading for +
  Number operator + (Number obj){
    Number temp;
    temp.value = value + obj.value;
    return temp;
  }
  // Function to display value
  void display(){
    cout << "Value: " << value << endl;
  }
};

int main() {
    Number n1(10), n2(20);
    Number n3;

    n3 = n1 + n2; // Operator + is overloaded

    n3.display();

    return 0;

}