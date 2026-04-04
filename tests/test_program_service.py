from services.program_service import generate_program

def test_program_generation():
    program = generate_program()
    assert program is not None