"""
Problem 3: Contact Manager with Functions
Practice writing functions that manage a list of dictionaries (contacts).
"""

# Helper function definition (must be defined before add_contact)
def create_contact(name, phone, email=""):
    """
    Create a contact dictionary.

    Args:
        name (str): Contact name
        phone (str): Contact phone number
        email (str): Contact email (optional)

    Returns:
        dict: Contact dictionary with keys 'name', 'phone', 'email'
    """
    # TODO: Implement this function
    return {
        'name': name,
        'phone': phone,
        'email': email
    }


def add_contact(contacts, name, phone, email=""):
    """
    Add a new contact to the contacts list.

    Args:
        contacts (list): List of contact dictionaries
        name (str): Contact name
        phone (str): Contact phone
        email (str): Contact email (optional)

    Returns:
        dict: The newly created contact
    """
    # TODO: Implement this function
    # 1. Create a contact using create_contact()
    new_contact = create_contact(name, phone, email)
    
    # 2. Add it to the contacts list
    contacts.append(new_contact)
    
    # 3. Return the contact
    return new_contact


def search_contacts(contacts, search_term):
    """
    Search for contacts by name or phone (partial match).

    Args:
        contacts (list): List of contact dictionaries
        search_term (str): Term to search for

    Returns:
        list: List of matching contacts
    """
    # TODO: Implement this function
    # Find contacts where search_term appears in name OR phone
    term = search_term.lower()
    
    matching_contacts = [
        contact for contact in contacts 
        if term in contact['name'].lower() or term in contact['phone']
    ]
    
    return matching_contacts


def delete_contact(contacts, name):
    """
    Delete a contact by name.

    Args:
        contacts (list): List of contact dictionaries
        name (str): Name of contact to delete

    Returns:
        bool: True if contact was deleted, False if not found
    """
    # TODO: Implement this function
    # Find the contact and remove it from the list
    name_to_delete = name.lower()
    
    # Iterate over the list using enumerate to get both the index (i)
    for i, contact in enumerate(contacts):
        if contact['name'].lower() == name_to_delete:
            # If the contact is found, remove it using its index (i)
            contacts.pop(i)
            return True # Successfully deleted
            
    return False # Contact not found


def count_contacts_with_email(contacts):
    """
    Count how many contacts have an email address.

    Args:
        contacts (list): List of contact dictionaries

    Returns:
        int: Number of contacts with non-empty email
    """
    # TODO: Implement this function
    # Count contacts where email is not empty
    # Use sum() over a generator expression for conciseness
    return sum(1 for contact in contacts if contact.get('email'))


def get_all_phone_numbers(contacts):
    """
    Extract all phone numbers from contacts.

    Args:
        contacts (list): List of contact dictionaries

    Returns:
        list: List of phone numbers
    """
    # TODO: Implement this function
    # Extract phone number from each contact
    # Use list comprehension
    return [contact['phone'] for contact in contacts]


def sort_contacts_by_name(contacts):
    """
    Return a new list of contacts sorted alphabetically by name.

    Args:
        contacts (list): List of contact dictionaries

    Returns:
        list: New list sorted by name
    """
    # TODO: Implement this function
    # Use sorted() with a key function
    return sorted(contacts, key=lambda c: c['name'])


def contact_exists(contacts, name):
    """
    Check if a contact with the given name exists.

    Args:
        contacts (list): List of contact dictionaries
        name (str): Name to check

    Returns:
        bool: True if contact exists, False otherwise
    """
    # TODO: Implement this function
    # Check if a contact with the given name exists by iterating over the list.
    name_to_check = name.lower()
    
    for contact in contacts:
        if contact['name'].lower() == name_to_check:
            return True # Found!
            
    return False # Not found


# --- Test Cases ---

if __name__ == "__main__":
    print("Testing Mini Contact Manager...")
    print("-" * 50)
    
    # Initialize a test list
    test_contacts = []

    # Test 1: create_contact (Isolated test)
    print("Test 1: create_contact")
    contact = create_contact("Alice", "555-0001", "alice@email.com")
    print(f"Created: {contact}")
    assert contact == {'name': 'Alice', 'phone': '555-0001', 'email': 'alice@email.com'}
    print("✓ Passed\n")

    # Test 2: add_contact
    print("Test 2: add_contact")
    add_contact(test_contacts, "Bob", "555-0002")
    add_contact(test_contacts, "Charlie", "555-0003", "charlie@email.com")
    assert len(test_contacts) == 2
    assert test_contacts[1]['name'] == 'Charlie'
    print(f"Contacts after adding: {[c['name'] for c in test_contacts]}")
    print("✓ Passed\n")
    
    # Test 3: search_contacts
    print("Test 3: search_contacts")
    search_result = search_contacts(test_contacts, "bob")
    assert len(search_result) == 1
    assert search_result[0]['name'] == 'Bob'
    
    search_result_phone = search_contacts(test_contacts, "0003")
    assert len(search_result_phone) == 1
    assert search_result_phone[0]['name'] == 'Charlie'
    print("✓ Passed\n")
    
    # Test 4: contact_exists
    print("Test 4: contact_exists")
    assert contact_exists(test_contacts, "Charlie") == True
    assert contact_exists(test_contacts, "david") == False
    print("✓ Passed\n")
    
    # Test 5: delete_contact
    print("Test 5: delete_contact")
    assert delete_contact(test_contacts, "Bob") == True
    assert len(test_contacts) == 1
    assert delete_contact(test_contacts, "NonExistent") == False
    print("✓ Passed\n")
    
    # Add a third contact for sorting and counting tests
    add_contact(test_contacts, "Alice", "555-0001", "alice@email.com")
    
    # Test 6: count_contacts_with_email
    print("Test 6: count_contacts_with_email")
    # Charlie and Alice have emails, Bob was deleted. Count should be 2.
    assert count_contacts_with_email(test_contacts) == 2
    print("✓ Passed\n")

    # Test 7: get_all_phone_numbers
    print("Test 7: get_all_phone_numbers")
    # Should be 555-0003 (Charlie) and 555-0001 (Alice)
    phones = get_all_phone_numbers(test_contacts)
    assert '555-0003' in phones and '555-0001' in phones and len(phones) == 2
    print("✓ Passed\n")

    # Test 8: sort_contacts_by_name
    print("Test 8: sort_contacts_by_name")
    sorted_contacts = sort_contacts_by_name(test_contacts)
    # List is currently ['Charlie', 'Alice']. Should become ['Alice', 'Charlie']
    assert [c['name'] for c in sorted_contacts] == ['Alice', 'Charlie']
    print("✓ Passed\n")


    print("=" * 50)
    print("All tests passed! Problem 3 is complete!")
    
