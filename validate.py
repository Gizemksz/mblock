import json
import zipfile

def validate_sb3():
    try:
        with zipfile.ZipFile('triangle_simulation.sb3', 'r') as zf:
            project_json = zf.read('project.json').decode('utf-8')
            project = json.loads(project_json)
            
        print("Loaded project.json successfully!")
        
        # Collect all variables in the project
        all_variables = {}
        for target in project.get('targets', []):
            all_variables.update(target.get('variables', {}))
        
        # Check targets
        for target in project.get('targets', []):
            name = target.get('name')
            blocks = target.get('blocks', {})
            print(f"\nValidating target: {name} ({len(blocks)} blocks)")
            
            # Validate block connections
            
            # Validate block connections
            for block_id, block in blocks.items():
                # Check next
                nxt = block.get('next')
                if nxt and nxt not in blocks:
                    print(f"  [ERROR] Block {block_id} has invalid next reference: {nxt}")
                
                # Check parent
                parent = block.get('parent')
                if parent and parent not in blocks:
                    print(f"  [ERROR] Block {block_id} has invalid parent reference: {parent}")
                
                # Check inputs
                inputs = block.get('inputs', {})
                for input_name, input_val in inputs.items():
                    # Check if it references a block
                    if isinstance(input_val, list) and len(input_val) > 1:
                        ref_type = input_val[0]
                        ref_val = input_val[1]
                        
                        # Type 1 is shadow, 2 is no shadow, 3 is shadow + block
                        if ref_type in [1, 2, 3]:
                            if isinstance(ref_val, str) and ref_val not in blocks:
                                print(f"  [ERROR] Block {block_id} input {input_name} references non-existent block: {ref_val}")
                            elif isinstance(ref_val, list) and len(ref_val) > 1:
                                # Sometimes it's a variable reference [12, name, id]
                                inner_type = ref_val[0]
                                if inner_type == 12:
                                    var_id = ref_val[2]
                                    if var_id not in all_variables:
                                        print(f"  [WARNING] Block {block_id} references undefined variable ID: {var_id}")
                                
                # Check fields
                fields = block.get('fields', {})
                for field_name, field_val in fields.items():
                    if isinstance(field_val, list) and len(field_val) > 1:
                        if field_name == "VARIABLE":
                            var_id = field_val[1]
                            if var_id not in all_variables:
                                print(f"  [ERROR] Block {block_id} references undefined variable ID in fields: {var_id}")

        print("\nValidation complete!")

    except Exception as e:
        print(f"Exception occurred: {e}")

if __name__ == "__main__":
    validate_sb3()
