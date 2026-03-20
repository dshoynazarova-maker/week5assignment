from abc import ABC, abstractmethod

class Filter(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def apply(self, value):
        pass
    def check(self, value):
        a = self.apply(value)
        status = "PASS" if a else "FAIL"
        print(f"[{status}] {self.name}: {value}")
        return a

class ExtensionFilter(Filter):
    def __init__(self, allowed):
        name = f"Extension({','.join(allowed)})"
        super().__init__(name)
        self.allowed = allowed

    def apply(self, value):
        found_match = False
        
        for a in self.allowed:
            target = "." + a
            length = len(target)
            last = value[-length:]
            if last == target:
                found_match = True
                break
        result = found_match
        return result
class MaxSizeFilter(Filter):
    def __init__(self, max_size):
        super().__init__(f"MaxSize({max_size})")
        self.max_size = max_size

    def apply(self, value):
        result = len(value) <= self.max_size
        return result

class NoSpacesFilter(Filter):
    def __init__(self):
        super().__init__("NoSpaces")

    def apply(self, value):
        result = " " not in value
        return result

class StartsWithLetterFilter:
    def __init__(self):
        self.name = "StartsWithLetter"

    def apply(self, value):
        result = False
        if value != "":
            first = value[0]
            if ('a' <= first <= 'z') or ('A' <= first <= 'Z'):
                result = True
        return result
    def check(self, value):
        passed = self.apply(value)
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {self.name}: {value}")
        result = passed
        return result

class UploadReport:
    def __init__(self):
        self.entries = []

    def add(self, filter_name, value, passed):
        self.entries.append((filter_name, value, passed))

    def summary(self):
        total = len(self.entries)
        passed = sum(1 for e in self.entries if e[2])
        failed = total - passed
        print(f"Total: {total}, Passed: {passed}, Failed: {failed}")

class UploadField:
    def __init__(self, field_name):
        self.field_name = field_name
        self.filters = []
        self.report = UploadReport()

    def add_filter(self, filter_obj):
        self.filters.append(filter_obj)

    def validate(self, value):
        print(f'Validating {self.field_name}: "{value}"')
        all_passed = True
        for f in self.filters:
            passed = f.check(value)
            self.report.add(f.name, value, passed)
            if not passed:
                all_passed = False
        result = all_passed
        return result

    def show_report(self):
        print(f"--- Report for {self.field_name} ---")
        self.report.summary()
upload = UploadField('avatar')
upload.add_filter(ExtensionFilter(['jpg', 'png', 'pdf']))
upload.add_filter(MaxSizeFilter(20))
upload.add_filter(NoSpacesFilter())
upload.add_filter(StartsWithLetterFilter())

valid1 = upload.validate('profile_pic.jpg')
print(f'Valid: {valid1}')
print()

valid2 = upload.validate('my document.exe')
print(f'Valid: {valid2}')
print()

valid3 = upload.validate('123.png')
print(f'Valid: {valid3}')
print()

upload.show_report()

try:
    f = Filter('test')
except TypeError:
    print('Cannot instantiate abstract class')