from elftools.elf.elffile import ELFFile
import os

def list_functions(so_file):
    if not os.path.isfile(so_file):
        print(f"Error: {so_file} does not exist.")
        return

    with open(so_file, 'rb') as f:
        elf = ELFFile(f)
        dynsym = elf.get_section_by_name('.dynsym')
        if not dynsym:
            print("No dynamic symbol table found.")
            return

        functions = []
        for symbol in dynsym.iter_symbols():
            if symbol['st_info']['type'] == 'STT_FUNC':
                sym_bind = symbol['st_info']['bind']
                shndx = symbol['st_shndx']

                if shndx == 'SHN_UNDEF':
                    status = 'U'
                elif sym_bind == 'STB_WEAK':
                    status = 'w'
                else:
                    status = 'T'
                functions.append((status, symbol.name))

        functions.sort(key=lambda x: x[1])
        results=list()
        for status, name in functions:
            results.append(f"{status} {name}")
        return results