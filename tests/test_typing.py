from pydantic import ValidationError, TypeAdapter
from pytracer.typing import NonEmptyString, PasswordString, HostnameString, validate_nocall, remove_container_type_if, OptionalIfNo
from pytracer.util import deepcopy_function
from pytest import raises

def validation_test(annotation: type, value):
    valid = True
    try:
        TypeAdapter(annotation).validate_python(value)
    except ValidationError:
        valid = False

    return valid

class TestTyping():
    def test_passwordstring(self):
        assert validation_test(PasswordString, "i") # Valid String
        assert validation_test(PasswordString, "il0v3c!sc0") # "Strong" password
        assert not validation_test(PasswordString, "") # No empty Strings
        assert not validation_test(PasswordString, "5" * 182) # Length limit
        assert not validation_test(PasswordString, 50) # No integers

    def test_hostnamestring(self):
        assert validation_test(HostnameString, "R1") # Valid String
        assert not validation_test(HostnameString, "") # No empty Strings
        assert not validation_test(HostnameString, "5" * 182) # Length limit
        assert not validation_test(HostnameString, 50) # No integers

    def test_nonemptystring(self):
        assert validation_test(NonEmptyString, "i") # Valid String
        assert not validation_test(NonEmptyString, "") # No empty Strings
        assert validation_test(NonEmptyString, "5" * 182) # No length limit
        assert not validation_test(NonEmptyString, 50) # No integers

    def test_validate_nocall(self):
        def myfun(a: int, b: int): pass
        
        validate_nocall(myfun, a=5, b=6)
        with raises(ValidationError):
            validate_nocall(myfun, a=5, b="str")

    def test_remove_container_type_if(self):
        def myfun(a: int, b: OptionalIfNo[int]): pass

        remove_container_type_if(False, myfun, OptionalIfNo)

        assert myfun.__annotations__ == {'a': int, 'b': OptionalIfNo[int]}

        remove_container_type_if(True, myfun, OptionalIfNo)
        assert myfun.__annotations__ == {'a': int, 'b': int}
