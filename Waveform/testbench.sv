`timescale 1ns/1ps
module tb_controller;
  reg reset;
  reg enable;
  reg input_a;
  reg input_b;
  wire output_y;
  
  controller dut(
    .reset(reset),
    .enable(enable),
    .input_a(input_a),
    .input_b(input_b),
    .output_y(output_y)
  );
  
  integer file;
  integer scan_result;
  integer expected_output;
  integer test_count;
  integer pass_count;
  integer fail_count;
  
  initial begin
    $dumpfile("controller_waveform.vcd");
    $dumpvars(0, tb_controller);
    test_count = 0;
    pass_count = 0;
    fail_count = 0;

    file = $fopen("controller_input.csv", "r");

    if (file == 0) begin
      
        $display("ERROR: Cannot open CSV file");
        $finish;
      
    end
    
    scan_result = $fscanf(file, "%d,%d,%d,%d,%d",reset,enable,input_a,input_b,expected_output);
    $display("ID  | Inputs  |   Expected  |  Observed  | Result");
    $display("------------------------------------------------");
      while (scan_result == 5) begin
        
        #10;
        
        if(output_y === expected_output) begin
          
          $display("T%02d | %b %b %b %b | Expected: %0d | Observed: %b | PASS",test_count +1,reset,enable,input_a,input_b,expected_output,output_y);
          pass_count = pass_count +1;
          
        end
        
        else begin
          
          $display("T%02d | %b %b %b %b | Expected: %0d | Observed: %b | FAIL",test_count+1,reset,enable,input_a,input_b,expected_output,output_y);
          fail_count =fail_count + 1;
          
        end

        test_count = test_count + 1;
        
        scan_result = $fscanf(file,"%d,%d,%d,%d,%d",reset,enable,input_a,input_b,expected_output);
        
      end
    
    $fclose(file);
    $display("------------------------------------------------");
    $display("Total tests: %0d", test_count);
    $display("Passed: %0d", pass_count); 
    $display("Failed: %0d", fail_count);
    $finish;

  end
endmodule
