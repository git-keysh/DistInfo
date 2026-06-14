import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import re
import wmi

class DriveInfoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Drive Information Viewer")
        self.root.geometry("1000x600")
        
        # Style configuration
        style = ttk.Style()
        style.theme_use('clam')
        
        # Main frame
        main_frame = ttk.Frame(root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(main_frame, text="Physical Drives and Partitions Information", 
                                font=('Arial', 14, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=10)
        
        # Create treeview for physical drives
        ttk.Label(main_frame, text="Physical Drives:", font=('Arial', 11, 'bold')).grid(
            row=1, column=0, sticky=tk.W, pady=5)
        
        self.drive_tree = ttk.Treeview(main_frame, columns=('Disk', 'Model', 'Serial', 'Size', 'Type'), 
                                       show='headings', height=8)
        self.drive_tree.heading('Disk', text='Disk #')
        self.drive_tree.heading('Model', text='Model')
        self.drive_tree.heading('Serial', text='Serial Number')
        self.drive_tree.heading('Size', text='Size (GB)')
        self.drive_tree.heading('Type', text='Media Type')
        
        self.drive_tree.column('Disk', width=80)
        self.drive_tree.column('Model', width=300)
        self.drive_tree.column('Serial', width=200)
        self.drive_tree.column('Size', width=100)
        self.drive_tree.column('Type', width=100)
        
        self.drive_tree.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # Scrollbar for drive tree
        drive_scroll = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=self.drive_tree.yview)
        drive_scroll.grid(row=2, column=1, sticky=(tk.N, tk.S))
        self.drive_tree.configure(yscrollcommand=drive_scroll.set)
        
        # Bind selection event
        self.drive_tree.bind('<<TreeviewSelect>>', self.on_drive_select)
        
        # Create treeview for partitions
        ttk.Label(main_frame, text="Partitions for Selected Drive:", font=('Arial', 11, 'bold')).grid(
            row=3, column=0, sticky=tk.W, pady=(20, 5))
        
        self.partition_tree = ttk.Treeview(main_frame, 
                                          columns=('Partition', 'Drive', 'Label', 'Size', 'FileSystem', 'Type'),
                                          show='headings', height=10)
        self.partition_tree.heading('Partition', text='Partition #')
        self.partition_tree.heading('Drive', text='Drive Letter')
        self.partition_tree.heading('Label', text='Volume Label')
        self.partition_tree.heading('Size', text='Size (GB)')
        self.partition_tree.heading('FileSystem', text='File System')
        self.partition_tree.heading('Type', text='Partition Type')
        
        self.partition_tree.column('Partition', width=80)
        self.partition_tree.column('Drive', width=100)
        self.partition_tree.column('Label', width=150)
        self.partition_tree.column('Size', width=100)
        self.partition_tree.column('FileSystem', width=100)
        self.partition_tree.column('Type', width=150)
        
        self.partition_tree.grid(row=4, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # Scrollbar for partition tree
        part_scroll = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=self.partition_tree.yview)
        part_scroll.grid(row=4, column=1, sticky=(tk.N, tk.S))
        self.partition_tree.configure(yscrollcommand=part_scroll.set)
        
        # Button frame
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=5, column=0, pady=10)
        
        ttk.Button(button_frame, text="Refresh", command=self.refresh_data).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Export to Text", command=self.export_to_text).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Exit", command=root.quit).pack(side=tk.LEFT, padx=5)
        
        # Configure grid weights
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)
        main_frame.rowconfigure(4, weight=1)
        
        # Load data
        self.refresh_data()
    
    def get_drive_info(self):
        """Get information about all physical drives using WMI"""
        drives_info = []
        try:
            c = wmi.WMI()
            
            for disk in c.Win32_DiskDrive():
                drive_info = {
                    'Disk': disk.Index,
                    'Model': disk.Model.strip() if disk.Model else 'Unknown',
                    'Serial': disk.SerialNumber.strip() if disk.SerialNumber else 'Unknown',
                    'Size': f"{int(disk.Size) // (1024**3)}" if disk.Size else 'Unknown',
                    'Type': disk.MediaType if disk.MediaType else 'Unknown',
                    'DeviceID': disk.DeviceID
                }
                drives_info.append(drive_info)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to get drive information: {str(e)}")
        
        return drives_info
    
    def get_partition_info(self, disk_index):
        """Get partition information for a specific disk"""
        partitions_info = []
        try:
            c = wmi.WMI()
            
            # Get partitions for the selected disk
            query = f"ASSOCIATORS OF {{Win32_DiskDrive.DeviceID='\\\\.\\PHYSICALDRIVE{disk_index}'}} WHERE AssocClass=Win32_DiskDriveToDiskPartition"
            
            for partition in c.query(query):
                part_info = {
                    'Partition': partition.Index if hasattr(partition, 'Index') else 'N/A',
                    'DeviceID': partition.DeviceID,
                    'Size': f"{int(partition.Size) // (1024**3)}" if partition.Size else 'Unknown',
                    'Type': partition.Type if partition.Type else 'Unknown',
                    'Drive': '',
                    'Label': '',
                    'FileSystem': ''
                }
                
                # Get logical disk mapping
                logical_query = f"ASSOCIATORS OF {{Win32_DiskPartition.DeviceID='{partition.DeviceID}'}} WHERE AssocClass=Win32_LogicalDiskToPartition"
                for logical_disk in c.query(logical_query):
                    part_info['Drive'] = logical_disk.DeviceID
                    part_info['Label'] = logical_disk.VolumeName if logical_disk.VolumeName else ''
                    part_info['FileSystem'] = logical_disk.FileSystem if logical_disk.FileSystem else ''
                
                partitions_info.append(part_info)
            
        except Exception as e:
            print(f"Error getting partition info: {str(e)}")
        
        return partitions_info
    
    def refresh_data(self):
        """Refresh all data in the treeviews"""
        # Clear existing data
        for item in self.drive_tree.get_children():
            self.drive_tree.delete(item)
        for item in self.partition_tree.get_children():
            self.partition_tree.delete(item)
        
        # Populate drives
        drives = self.get_drive_info()
        for drive in drives:
            self.drive_tree.insert('', tk.END, values=(
                drive['Disk'],
                drive['Model'],
                drive['Serial'],
                drive['Size'],
                drive['Type']
            ))
    
    def on_drive_select(self, event):
        """Handle drive selection to show partitions"""
        selection = self.drive_tree.selection()
        if not selection:
            return
        
        # Clear partition display
        for item in self.partition_tree.get_children():
            self.partition_tree.delete(item)
        
        # Get selected drive
        item = self.drive_tree.item(selection[0])
        disk_index = item['values'][0]
        
        # Get and display partitions
        partitions = self.get_partition_info(disk_index)
        for partition in partitions:
            self.partition_tree.insert('', tk.END, values=(
                partition['Partition'],
                partition['Drive'],
                partition['Label'],
                partition['Size'],
                partition['FileSystem'],
                partition['Type']
            ))
    
    def export_to_text(self):
        """Export drive information to a text file"""
        try:
            with open('drive_info.txt', 'w') as f:
                f.write("PHYSICAL DRIVE INFORMATION\n")
                f.write("=" * 80 + "\n\n")
                
                # Export physical drives
                for item in self.drive_tree.get_children():
                    values = self.drive_tree.item(item)['values']
                    f.write(f"Disk #{values[0]}: {values[1]}\n")
                    f.write(f"  Serial: {values[2]}\n")
                    f.write(f"  Size: {values[3]} GB\n")
                    f.write(f"  Type: {values[4]}\n\n")
                
                f.write("\nPARTITION INFORMATION\n")
                f.write("=" * 80 + "\n\n")
                
                # Export partitions
                for item in self.partition_tree.get_children():
                    values = self.partition_tree.item(item)['values']
                    f.write(f"Partition #{values[0]}: {values[1]}\n")
                    f.write(f"  Label: {values[2]}\n")
                    f.write(f"  Size: {values[3]} GB\n")
                    f.write(f"  File System: {values[4]}\n")
                    f.write(f"  Type: {values[5]}\n\n")
            
            messagebox.showinfo("Success", "Drive information exported to 'drive_info.txt'")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export: {str(e)}")

def main():
    # Check if WMI is available
    try:
        import wmi
    except ImportError:
        print("Installing required package: wmi")
        subprocess.check_call(['pip', 'install', 'wmi'])
        import wmi
    
    root = tk.Tk()
    app = DriveInfoGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()