from pytracer.util import deepcopy_function, no_if, format_optionals_in_order
from pytest import raises

class TestUtil():
    def test_no_if(self):
        # Without parameters
        assert no_if(True, "hello") == "no hello"
        assert no_if(False, "hello") == "hello"

        # With parameters
        assert no_if(False, "hello", "world") == "hello world"
        assert no_if(True, "hello", "world") == "no hello"

    def test_format_options_in_order(self):
        # Well-formed
        assert format_optionals_in_order(["100", None, None]) == "100"
        assert format_optionals_in_order(["100", "i", None]) == "100 i"
        assert format_optionals_in_order(["100", "i", "i"]) == "100 i i"
        assert format_optionals_in_order([None, None, None]) == ""
        
        with raises(ValueError):
            format_optionals_in_order([None, "oh"])

        with raises(ValueError):
            format_optionals_in_order(["100", None, "100"])

        with raises(ValueError):
            format_optionals_in_order([None, None, "e"])

    def test_deepcopy_function(self):
        f = deepcopy_function
        assert id(deepcopy_function(f)) != id(f)
        assert id(deepcopy_function(f).__annotations__) != id(f.__annotations__)
