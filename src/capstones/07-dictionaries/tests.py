from contacts import Contacts


# ---------- Construction / __len__ ----------

def test_new_contacts_is_empty():
    c = Contacts()
    assert len(c) == 0


def test_len_increases_with_add():
    c = Contacts()
    c.add("Ada", "555-0001", "ada@example.com")
    assert len(c) == 1
    c.add("Linus", "555-0002", "linus@example.com")
    assert len(c) == 2


# ---------- add / get ----------

def test_add_then_get_returns_dict_with_phone_and_email():
    c = Contacts()
    c.add("Ada", "555-0001", "ada@example.com")
    record = c.get("Ada")
    assert record == {"phone": "555-0001", "email": "ada@example.com"}


def test_get_missing_name_returns_none():
    c = Contacts()
    assert c.get("Nobody") is None


def test_get_missing_name_does_not_raise():
    c = Contacts()
    c.add("Ada", "555-0001", "ada@example.com")
    # Must not raise KeyError.
    result = c.get("Turing")
    assert result is None


def test_add_overwrites_existing_contact():
    c = Contacts()
    c.add("Ada", "555-0001", "ada@example.com")
    c.add("Ada", "555-9999", "ada@new.com")
    assert c.get("Ada") == {"phone": "555-9999", "email": "ada@new.com"}
    assert len(c) == 1  # still one contact, not two


# ---------- remove ----------

def test_remove_existing_contact():
    c = Contacts()
    c.add("Ada", "555-0001", "ada@example.com")
    c.add("Linus", "555-0002", "linus@example.com")
    c.remove("Ada")
    assert c.get("Ada") is None
    assert len(c) == 1


def test_remove_missing_contact_does_not_raise():
    c = Contacts()
    c.add("Ada", "555-0001", "ada@example.com")
    # Must not raise.
    c.remove("Turing")
    assert len(c) == 1
    assert c.get("Ada") is not None


def test_remove_from_empty_does_not_raise():
    c = Contacts()
    c.remove("Anyone")
    assert len(c) == 0


# ---------- all_names ----------

def test_all_names_empty_is_empty_list():
    c = Contacts()
    assert c.all_names() == []


def test_all_names_returns_sorted_list():
    c = Contacts()
    c.add("Linus", "555-0002", "linus@example.com")
    c.add("Ada", "555-0001", "ada@example.com")
    c.add("Grace", "555-0003", "grace@example.com")
    assert c.all_names() == ["Ada", "Grace", "Linus"]


def test_all_names_returns_list_not_view():
    c = Contacts()
    c.add("Ada", "555-0001", "ada@example.com")
    result = c.all_names()
    assert isinstance(result, list)


# ---------- find_by_email ----------

def test_find_by_email_returns_matching_name():
    c = Contacts()
    c.add("Ada", "555-0001", "ada@example.com")
    c.add("Linus", "555-0002", "linus@example.com")
    assert c.find_by_email("linus@example.com") == "Linus"


def test_find_by_email_returns_none_when_missing():
    c = Contacts()
    c.add("Ada", "555-0001", "ada@example.com")
    assert c.find_by_email("nobody@example.com") is None


def test_find_by_email_on_empty_contacts():
    c = Contacts()
    assert c.find_by_email("anyone@example.com") is None


# ---------- integration ----------

def test_full_workflow():
    c = Contacts()
    c.add("Ada", "555-0001", "ada@example.com")
    c.add("Linus", "555-0002", "linus@example.com")
    c.add("Grace", "555-0003", "grace@example.com")
    assert len(c) == 3
    assert c.find_by_email("grace@example.com") == "Grace"
    c.remove("Linus")
    assert len(c) == 2
    assert c.get("Linus") is None
    assert c.all_names() == ["Ada", "Grace"]


def test_add_remove_add_same_name():
    c = Contacts()
    c.add("Ada", "555-0001", "old@example.com")
    c.remove("Ada")
    assert c.get("Ada") is None
    c.add("Ada", "555-0002", "new@example.com")
    assert c.get("Ada") == {"phone": "555-0002", "email": "new@example.com"}


def test_find_by_email_after_overwrite():
    c = Contacts()
    c.add("Ada", "555-0001", "old@example.com")
    c.add("Ada", "555-0001", "new@example.com")
    # The old email should no longer point to anyone.
    assert c.find_by_email("old@example.com") is None
    assert c.find_by_email("new@example.com") == "Ada"
