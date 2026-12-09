import os
import sys
sys.path.append(os.getcwd()+'/boat_edit_to_github')
from boat_edit_to_github.lambda_function import get_members_by_name, owner_record

members = [
        {'status': 'Paid Up', 'firstname': 'A', 'lastname': 'Bird', 'ID': 1, 'membership': 1},
        {'status': 'Paid Up', 'firstname': 'A', 'lastname': 'Bird', 'ID': 2, 'membership': 2},
        {'status': 'Paid Up', 'firstname': 'A', 'lastname': 'Cat', 'ID': 3, 'membership': 3},
    ]

def test_get_members_by_name():
    assert get_members_by_name('A FISH', members) == []
    assert get_members_by_name('A CAT', members) == [members[2]]
    assert get_members_by_name('A BIRD', members) == [members[0], members[1]]

def test_owner_record():
    assert owner_record({ 'id': 1 }, members) == { 'id': 1 }
    assert owner_record({ 'id': 1, 'name': 'Dr Who' }, members) == { 'id': 1 }
    assert owner_record({ 'name': 'a cat' }, members) == { 'id': 3, 'member': 3, 'note': 'please check this is not a namesake'}
    assert owner_record({ 'name': ' a cat' }, members) == { 'id': 3, 'member': 3, 'note': 'please check this is not a namesake'}
    assert owner_record({ 'share': 64, 'name': 'a cat' }, members) == { 'share': 64, 'id': 3, 'member': 3, 'note': 'please check this is not a namesake' }
