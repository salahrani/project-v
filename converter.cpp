#include <iostream>
#include <string>

using namespace std;

int main(int argc, char* argv[]) {
    int base1 = 10, base2 = 10;
    string number = "";
    bool isWebMode = false;

    if (argc == 4) {
        isWebMode = true;
        number = argv[1];
        base1 = stoi(argv[2]);
        base2 = stoi(argv[3]);
    } else {
        int fromChoice, toChoice;
        cout << "=== Smart Number System Converter (C++) ===\n";
        cout << "1. Decimal (10)\n2. Binary (2)\n3. Octal (8)\n4. Hexadecimal (16)\n";
        cout << "From base (1-4): "; cin >> fromChoice;
        cout << "To base (1-4): "; cin >> toChoice;
        cout << "Enter number (e.g. 25.625): "; cin >> number;

        if (fromChoice == 1) base1 = 10;
        else if (fromChoice == 2) base1 = 2;
        else if (fromChoice == 3) base1 = 8;
        else if (fromChoice == 4) base1 = 16;
        else return 0;

        if (toChoice == 1) base2 = 10;
        else if (toChoice == 2) base2 = 2;
        else if (toChoice == 3) base2 = 8;
        else if (toChoice == 4) base2 = 16;
        else return 0;
    }

    // فصل الجزء الصحيح عن الجزء الكسري (إن وجد)
    string intPart = "", fracPart = "";
    bool hasDot = false;
    for (int i = 0; i < (int)number.length(); i++) {
        if (number[i] == '.') {
            if (hasDot) { // أكثر من علامة عشرية
                if (isWebMode) cout << "ERROR" << endl;
                return 0;
            }
            hasDot = true;
        } else {
            if (!hasDot) intPart += number[i];
            else fracPart += number[i];
        }
    }
    if (intPart == "" && fracPart == "") {
        if (isWebMode) cout << "ERROR" << endl;
        return 0;
    }
    if (intPart == "") intPart = "0";

    // ---------------------------------------------------------
    // الخطوة 1: تحويل الجزء الصحيح والكسري إلى Decimal (Base 10)
    // ---------------------------------------------------------
    long long decInt = 0;
    long long power = 1;
    int exp = 0;
    string step1Int = "";

    for (int i = (int)intPart.length() - 1; i >= 0; i--) {
        char ch = intPart[i];
        int digit = 0;
        if (ch >= '0' && ch <= '9') digit = ch - '0';
        else if (ch >= 'A' && ch <= 'F') digit = ch - 'A' + 10;
        else if (ch >= 'a' && ch <= 'f') digit = ch - 'a' + 10;
        else { if (isWebMode) cout << "ERROR" << endl; return 0; }

        if (digit >= base1) { if (isWebMode) cout << "ERROR" << endl; return 0; }

        string term = "(" + to_string(digit) + " × " + to_string(base1) + "^" + to_string(exp) + ")";
        step1Int = (step1Int == "") ? term : (term + " + " + step1Int);

        decInt += digit * power;
        power *= base1;
        exp++;
    }

    double decFrac = 0.0;
    double fracPower = 1.0 / base1;
    int negExp = -1;
    string step1Frac = "";

    for (int i = 0; i < (int)fracPart.length(); i++) {
        char ch = fracPart[i];
        int digit = 0;
        if (ch >= '0' && ch <= '9') digit = ch - '0';
        else if (ch >= 'A' && ch <= 'F') digit = ch - 'A' + 10;
        else if (ch >= 'a' && ch <= 'f') digit = ch - 'a' + 10;
        else { if (isWebMode) cout << "ERROR" << endl; return 0; }

        if (digit >= base1) { if (isWebMode) cout << "ERROR" << endl; return 0; }

        string term = "(" + to_string(digit) + " × " + to_string(base1) + "^" + to_string(negExp) + ")";
        step1Frac = (step1Frac == "") ? term : (step1Frac + " + " + term);

        decFrac += digit * fracPower;
        fracPower /= base1;
        negExp--;
    }

    // ---------------------------------------------------------
    // الخطوة 2: التحويل من Decimal إلى أي نظام (دالة داخلية بالمنطق البسيط)
    // ---------------------------------------------------------
    int allBases[4] = {10, 2, 8, 16};
    string results[4];
    string targetStepInt = "", targetStepFrac = "";

    for (int b = 0; b < 4; b++) {
        int currBase = allBases[b];

        // 1) تحويل الجزء الصحيح بالقسمة المتكررة
        string resInt = "";
        long long tempInt = decInt;
        if (tempInt == 0) {
            resInt = "0";
            if (currBase == base2) targetStepInt = "0 ÷ " + to_string(currBase) + " = 0  |  Remainder = 0;;";
        } else {
            while (tempInt > 0) {
                int rem = tempInt % currBase;
                char dChar = (rem < 10) ? (rem + '0') : ((rem - 10) + 'A');
                if (currBase == base2) {
                    targetStepInt += to_string(tempInt) + " ÷ " + to_string(currBase) + " = " +
                                     to_string(tempInt / currBase) + "  |  Remainder = " + string(1, dChar) + ";;";
                }
                resInt = dChar + resInt;
                tempInt /= currBase;
            }
        }

        // 2) تحويل الجزء الكسري بالضرب المتكرر (بحد أقصى 8 خانات)
        string resFrac = "";
        double tempFrac = decFrac;
        int limit = 0;
        while (tempFrac > 1e-9 && limit < 8) {
            double multiplied = tempFrac * currBase;
            int intDigit = (int)(multiplied + 1e-9);
            char dChar = (intDigit < 10) ? (intDigit + '0') : ((intDigit - 10) + 'A');
            if (currBase == base2) {
                targetStepFrac += to_string(tempFrac).substr(0, 6) + " × " + to_string(currBase) + " = " +
                                  to_string(multiplied).substr(0, 6) + "  |  Integer = " + string(1, dChar) + ";;";
            }
            resFrac += dChar;
            tempFrac = multiplied - intDigit;
            if (tempFrac < 0) tempFrac = 0;
            limit++;
        }

        results[b] = (resFrac == "") ? resInt : (resInt + "." + resFrac);
    }

    // تحديد النتيجة للنظام المطلوب (base2)
    string targetResult = results[0];
    if (base2 == 2) targetResult = results[1];
    else if (base2 == 8) targetResult = results[2];
    else if (base2 == 16) targetResult = results[3];

    if (isWebMode) {
        cout << results[0] << "###" << results[1] << "###" << results[2] << "###" << results[3] << "###"
             << targetResult << "###" << step1Int << "###" << step1Frac << "###"
             << targetStepInt << "###" << targetStepFrac << endl;
    } else {
        cout << "\nConverted Result: " << targetResult << endl;
    }

    return 0;
}
