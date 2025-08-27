from vision.parrot_detector import detect_parrot

def test_detect_parrot():
    result = detect_parrot('fake_image.png')
    assert result['parrot']
