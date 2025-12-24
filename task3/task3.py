import sys
import json
import copy

def load_json(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(data, filename):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def fill_values(tests_structure, values_map):
    if isinstance(tests_structure, dict):
        if 'id' in tests_structure and tests_structure['id'] in values_map:
            tests_structure['value'] = values_map[tests_structure['id']]
        
        if 'values' in tests_structure:
            for item in tests_structure['values']:
                fill_values(item, values_map)
    
    elif isinstance(tests_structure, list):
        for item in tests_structure:
            fill_values(item, values_map)

if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(1)
    
    values_path = sys.argv[1]
    tests_path = sys.argv[2]
    report_path = sys.argv[3]
    
    values_data = load_json(values_path)
    tests_data = load_json(tests_path)
    
    if isinstance(values_data, dict) and 'values' in values_data:
        values_list = values_data['values']
    elif isinstance(values_data, list):
        values_list = values_data
    else:
        sys.exit(1)
    
    values_map = {}
    for item in values_list:
        if isinstance(item, dict) and 'id' in item and 'value' in item:
            values_map[item['id']] = item['value']
    
    report_data = copy.deepcopy(tests_data)
    
    fill_values(report_data, values_map)
    
    save_json(report_data, report_path)