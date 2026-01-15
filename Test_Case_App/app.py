import streamlit as st
import snowflake.connector
from snowflake.connector import DictCursor
from datetime import datetime

now = datetime.now()

timestampPath = f"{now.year:04d}{now.month:02d}{now.day:02d}_{now.hour:02d}{now.minute:02d}{now.second:02d}"

# Streamlit App Configuration
st.set_page_config(page_title="SQL INSERT-SELECT Generator", page_icon="🔍", layout="centered")

st.markdown("<h1 style='text-align: center;'>SQL Query Generator</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 18px; font-weight: 600;'>Fill in the values for each column to generate an insert query</p>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# Create tabs
tab1, tab2, tab3, tab4 = st.tabs(["PI_ATRBN_RULE", "PI_ATRBN_RULE_CNFGRN", "PI_ATRBN_RULE_CODEGEN", "EXECUTE QUERIES"])

# TAB 1: PI_ATRBN_RULE
with tab1:
    COLUMN_DEFINITIONS_TAB1 = [
        {"name": "EDL_LOAD_DTM", "type": "FUNCTION", "default": "CURRENT_TIMESTAMP"},
        {"name": "EDL_RUN_ID", "type": "VARIABLE", "default": "${edl_run_id}"},
        {"name": "RULE_ID", "type": "INTEGER", "default": "866"},
        {"name": "RULE_CD", "type": "VARCHAR", "default": "AF_TC007_DT"},
        {"name": "RULE_NM", "type": "VARCHAR", "default": "AF_TC007_DT"},
        {"name": "RULE_DESC", "type": "VARCHAR", "default": "Validate that AFNTY_TRMNTN_DT is calculated as High end date where AFNTY_TRMNTN_DT is calculated as greater than current date for PCP records"},
        {"name": "RULE_STTS_CD", "type": "VARCHAR", "default": "ACTIVE"},
        {"name": "SOR_DTM", "type": "FUNCTION", "default": "CURRENT_TIMESTAMP"},
        {"name": "LOAD_LOG_KEY", "type": "INTEGER", "default": "0"},
        {"name": "CRCTD_LOAD_LOG_KEY", "type": "INTEGER", "default": "0"},
        {"name": "UPDTD_LOAD_LOG_KEY", "type": "INTEGER", "default": "0"},
    ]
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        user_values_left_tab1 = []
        for i, col_def in enumerate(COLUMN_DEFINITIONS_TAB1[:6]):
            value = st.text_input(
                f"{col_def['name']}",
                value=col_def['default'],
                key=f"tab1_val_{i}"
            )
            user_values_left_tab1.append(value)
    
    with col2:
        user_values_right_tab1 = []
        for i, col_def in enumerate(COLUMN_DEFINITIONS_TAB1[6:], start=6):
            value = st.text_input(
                f"{col_def['name']}",
                value=col_def['default'],
                key=f"tab1_val_{i}"
            )
            user_values_right_tab1.append(value)
    
    user_values_tab1 = user_values_left_tab1 + user_values_right_tab1
    
    st.markdown("<br>", unsafe_allow_html=True)
    col_left, col_center, col_right = st.columns([0.1, 0.8, 0.1])
    with col_center:
        if st.button("🚀 Generate SQL Query", type="primary", use_container_width=True, key="tab1_btn"):
            if not all(user_values_tab1):
                st.warning("⚠️ Some values are missing. Please fill in all fields.")
            else:
                full_table = "${etl_stp_trgt_schma}.PI_ATRBN_RULE"
                col_names = [col_def['name'] for col_def in COLUMN_DEFINITIONS_TAB1]
                
                formatted_values = []
                for col_def, value in zip(COLUMN_DEFINITIONS_TAB1, user_values_tab1):
                    dtype = col_def['type']
                    if dtype == "FUNCTION":
                        formatted_val = value
                    elif dtype == "VARIABLE":
                        if value.startswith("'") and value.endswith("'"):
                            formatted_val = value
                        elif value.startswith("${"):
                            formatted_val = f"'{value}'"
                        else:
                            formatted_val = f"'{value}'"
                    elif dtype == "VARCHAR":
                        if value.startswith("'") and value.endswith("'"):
                            formatted_val = value
                        else:
                            formatted_val = f"'{value}'"
                    else:
                        formatted_val = value
                    formatted_values.append(formatted_val)
                
                insert_query = f"INSERT INTO {full_table} (\n"
                insert_query += ",\n".join([f"    {col}" for col in col_names])
                insert_query += "\n)\nSELECT\n"
                
                # Add each value with AS alias
                select_parts = []
                for col_def, formatted_val in zip(COLUMN_DEFINITIONS_TAB1, formatted_values):
                    select_parts.append(f"    {formatted_val} AS {col_def['name']}")
                
                insert_query += ",\n".join(select_parts)
                insert_query += ";"
                
                st.markdown("---")
                st.subheader("📋 Generated SQL Query")
                st.markdown("""
                <style>
                .stCodeBlock code {
                    white-space: pre-wrap !important;
                    word-wrap: break-word !important;
                }
                </style>
                """, unsafe_allow_html=True)
                st.code(insert_query, language="sql")
                st.download_button(
                    label="📥 Download SQL Query",
                    data=insert_query,
                    file_name=f"insert_select_PI_ATRBN_RULE_{timestampPath}.sql",
                    mime="text/plain",
                    type="secondary",
                    use_container_width=True
                )
                st.success("✅ SQL query generated successfully!")
                st.session_state.query_tab1 = insert_query
                st.snow()

# TAB 2: PI_ATRBN_RULE_CNFGRN
with tab2:
    COLUMN_DEFINITIONS_TAB2 = [
        {"name": "EDL_LOAD_DTM", "type": "FUNCTION", "default": "CURRENT_TIMESTAMP"},
        {"name": "EDL_RUN_ID", "type": "VARIABLE", "default": "${edl_run_id}"},
        {"name": "PRCS_NM", "type": "VARCHAR", "default": "AFNTY_TEST"},
        {"name": "RULE_ID", "type": "INTEGER", "default": "866"},
        {"name": "RULE_CNFGRN_DESC", "type": "VARCHAR", "default": "Validate that AFNTY_TRMNTN_DT is calculated as High end date where AFNTY_TRMNTN_DT is calculated as greater than current date for PCP records"},
        {"name": "RULE_EFCTV_DT", "type": "FUNCTION", "default": "CURRENT_DATE"},
        {"name": "RULE_TRMNTN_DT", "type": "VARCHAR", "default": "8888-12-31"},
        {"name": "SOR_DTM", "type": "FUNCTION", "default": "CURRENT_TIMESTAMP"},
        {"name": "LOAD_LOG_KEY", "type": "INTEGER", "default": "0"},
        {"name": "CRCTD_LOAD_LOG_KEY", "type": "INTEGER", "default": "0"},
        {"name": "UPDTD_LOAD_LOG_KEY", "type": "INTEGER", "default": "0"},
        {"name": "RULE_SQNC_NBR", "type": "INTEGER", "default": "866"},
        {"name": "RULE_TYPE_CD", "type": "VARCHAR", "default": "TEST"},
        {"name": "DROP_FAIL_IND", "type": "VARCHAR", "default": "N"},
        {"name": "SCRPT_NM", "type": "VARCHAR", "default": "RdaRuleCodegenTest.py"},
        {"name": "SCRPT_PATH_TXT", "type": "VARCHAR", "default": "files/scripts/snowflake/sql/pims_atrbn/ppltn_anlytcs/"},
        {"name": "PRE_RULE_BKUP_IND", "type": "VARCHAR", "default": "N"},
        {"name": "TRMNTN_DROP_LD_IND", "type": "VARCHAR", "default": "N"},
    ]
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        user_values_left_tab2 = []
        for i, col_def in enumerate(COLUMN_DEFINITIONS_TAB2[:9]):
            value = st.text_input(
                f"{col_def['name']}",
                value=col_def['default'],
                key=f"tab2_val_{i}"
            )
            user_values_left_tab2.append(value)
    
    with col2:
        user_values_right_tab2 = []
        for i, col_def in enumerate(COLUMN_DEFINITIONS_TAB2[9:], start=9):
            value = st.text_input(
                f"{col_def['name']}",
                value=col_def['default'],
                key=f"tab2_val_{i}"
            )
            user_values_right_tab2.append(value)
    
    user_values_tab2 = user_values_left_tab2 + user_values_right_tab2
    
    st.markdown("<br>", unsafe_allow_html=True)
    col_left, col_center, col_right = st.columns([0.1, 0.8, 0.1])
    with col_center:
        if st.button("🚀 Generate SQL Query", type="primary", use_container_width=True, key="tab2_btn"):
            if not all(user_values_tab2):
                st.warning("⚠️ Some values are missing. Please fill in all fields.")
            else:
                full_table = "${etl_stp_trgt_schma}.PI_ATRBN_RULE_CNFGRN"
                col_names = [col_def['name'] for col_def in COLUMN_DEFINITIONS_TAB2]
                
                formatted_values = []
                for col_def, value in zip(COLUMN_DEFINITIONS_TAB2, user_values_tab2):
                    dtype = col_def['type']
                    if dtype == "FUNCTION":
                        formatted_val = value
                    elif dtype == "VARIABLE":
                        if value.startswith("'") and value.endswith("'"):
                            formatted_val = value
                        elif value.startswith("${"):
                            formatted_val = f"'{value}'"
                        else:
                            formatted_val = f"'{value}'"
                    elif dtype == "VARCHAR":
                        if value.startswith("'") and value.endswith("'"):
                            formatted_val = value
                        else:
                            formatted_val = f"'{value}'"
                    else:
                        formatted_val = value
                    formatted_values.append(formatted_val)
                
                max_len = max(len(val) for val in formatted_values)
                select_parts = []
                for col_def, formatted_val in zip(COLUMN_DEFINITIONS_TAB2, formatted_values):
                    padded_val = formatted_val.ljust(max_len)
                    select_parts.append(f"{padded_val} AS {col_def['name']}")
                
                insert_query = f"INSERT INTO {full_table} (\n"
                insert_query += ",\n".join([f"    {col}" for col in col_names])
                insert_query += "\n)\nSELECT\n"
                
                # Add each value with AS alias
                insert_query += ",\n".join([f"    {part}" for part in select_parts])
                insert_query += ";"
                
                st.markdown("---")
                st.subheader("📋 Generated SQL Query")
                st.markdown("""
                <style>
                .stCodeBlock code {
                    white-space: pre-wrap !important;
                    word-wrap: break-word !important;
                }
                </style>
                """, unsafe_allow_html=True)
                st.code(insert_query, language="sql")
                st.download_button(
                    label="📥 Download SQL Query",
                    data=insert_query,
                    file_name=f"insert_select_PI_ATRBN_RULE_CNFGRN_{timestampPath}.sql",
                    mime="text/plain",
                    type="secondary",
                    use_container_width=True
                )
                st.success("✅ SQL query generated successfully!")
                st.session_state.query_tab2 = insert_query
                st.snow()

# TAB 3: PI_ATRBN_RULE_CODEGEN
with tab3:
    COLUMN_DEFINITIONS_TAB3 = [
        {"name": "EDL_LOAD_DTM", "type": "FUNCTION", "default": "CURRENT_TIMESTAMP"},
        {"name": "EDL_RUN_ID", "type": "VARIABLE", "default": "${edl_run_id}"},
        {"name": "RULE_ID", "type": "INTEGER", "default": "866"},
        {"name": "PRCS_NM", "type": "VARCHAR", "default": "AFNTY_TEST"},
        {"name": "RULE_DESC", "type": "VARCHAR", "default": "Validate that AFNTY_TRMNTN_DT is calculated as High end date where AFNTY_TRMNTN_DT is calculated as greater than current date for PCP records"},
        {"name": "RULE_EFCTV_DT", "type": "FUNCTION", "default": "CURRENT_DATE"},
        {"name": "RULE_TRMNTN_DT", "type": "VARCHAR", "default": "8888-12-31"},
        {"name": "RULE_JOIN_TXT", "type": "VARCHAR", "default": "FROM (SELECT MCID from d01_vbc.vbc.PI_AFNTY where AFNTY_FILE_TYPE_CD = 'PCP' and AFNTY_TRMNTN_DT > CURRENT_DATE and AFNTY_TRMNTN_DT <> '8888-12-31' group by 1)A"},
        {"name": "RULE_REPLC_TXT", "type": "VARCHAR", "default": "EDL_RUN_ID|WRK.EDL_RUN_ID:EDL_LOAD_DTM|WRK.EDL_LOAD_DTM"},
        {"name": "LOAD_LOG_KEY", "type": "INTEGER", "default": "0"},
        {"name": "SOR_DTM", "type": "FUNCTION", "default": "CURRENT_TIMESTAMP"},
        {"name": "CRCTD_LOAD_LOG_KEY", "type": "INTEGER", "default": "0"},
        {"name": "UPDTD_LOAD_LOG_KEY", "type": "INTEGER", "default": "0"},
        {"name": "WORK_TBL_DEL_IND", "type": "VARCHAR", "default": "Y"},
        {"name": "WORK_TBL_FLTR_TXT", "type": "VARCHAR", "default": "NA"},
        {"name": "RTN_FULL_SPAN_IND", "type": "VARCHAR", "default": "N"},
        {"name": "STFCN_STRT_DT_FLD_NM", "type": "VARCHAR", "default": "NA"},
        {"name": "STFCN_END_DT_FLD_NM", "type": "VARCHAR", "default": "NA"},
        {"name": "TEMP_STFCN_HASH_LGC_TXT", "type": "VARCHAR", "default": "NA"},
        {"name": "RTN_FULL_SPAN_REPLC_TXT", "type": "VARCHAR", "default": "NA"},
        {"name": "DSTNCT_RCRD_CD", "type": "VARCHAR", "default": "DISTINCT"},
        {"name": "WORK_TBL_NM", "type": "VARCHAR", "default": "NA_PP"},
        {"name": "GRP_BY_TXT", "type": "VARCHAR", "default": "NA"},
        {"name": "QLFY_TXT", "type": "VARCHAR", "default": "NA"},
    ]
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        user_values_left_tab3 = []
        for i, col_def in enumerate(COLUMN_DEFINITIONS_TAB3[:12]):
            # Use text_area for RULE_JOIN_TXT and RULE_REPLC_TXT
            if col_def['name'] in ['RULE_JOIN_TXT', 'RULE_REPLC_TXT']:
                value = st.text_area(
                    f"{col_def['name']}",
                    value=col_def['default'],
                    key=f"tab3_val_{i}",
                    height=150
                )
            else:
                value = st.text_input(
                    f"{col_def['name']}",
                    value=col_def['default'],
                    key=f"tab3_val_{i}"
                )
            user_values_left_tab3.append(value)
    
    with col2:
        user_values_right_tab3 = []
        for i, col_def in enumerate(COLUMN_DEFINITIONS_TAB3[12:], start=12):
            value = st.text_input(
                f"{col_def['name']}",
                value=col_def['default'],
                key=f"tab3_val_{i}"
            )
            user_values_right_tab3.append(value)
    
    user_values_tab3 = user_values_left_tab3 + user_values_right_tab3
    
    st.markdown("<br>", unsafe_allow_html=True)
    col_left, col_center, col_right = st.columns([0.1, 0.8, 0.1])
    with col_center:
        if st.button("🚀 Generate SQL Query", type="primary", use_container_width=True, key="tab3_btn"):
            if not all(user_values_tab3):
                st.warning("⚠️ Some values are missing. Please fill in all fields.")
            else:
                full_table = "${etl_stp_trgt_schma}.PI_ATRBN_RULE_CODEGEN"
                col_names = [col_def['name'] for col_def in COLUMN_DEFINITIONS_TAB3]
                
                formatted_values = []
                for col_def, value in zip(COLUMN_DEFINITIONS_TAB3, user_values_tab3):
                    dtype = col_def['type']
                    if dtype == "FUNCTION":
                        formatted_val = value
                    elif dtype == "VARIABLE":
                        if value.startswith("'") and value.endswith("'"):
                            formatted_val = value
                        elif value.startswith("${"):
                            formatted_val = f"'{value}'"
                        else:
                            formatted_val = f"'{value}'"
                    elif dtype == "VARCHAR":
                        # Special handling for RULE_REPLC_TXT - add line breaks after colons
                        if col_def['name'] == 'RULE_REPLC_TXT':
                            formatted_text = value.replace(':', ':\n')
                            if value.startswith("'") and value.endswith("'"):
                                formatted_val = formatted_text
                            else:
                                formatted_val = f"'{formatted_text}'"
                        else:
                            if value.startswith("'") and value.endswith("'"):
                                formatted_val = value
                            else:
                                formatted_val = f"'{value}'"
                    else:
                        formatted_val = value
                    formatted_values.append(formatted_val)
                
                # Get RULE_ID and PRCS_NM values for DELETE query
                rule_id_value = user_values_tab3[2]  # RULE_ID is at index 2
                prcs_nm_value = user_values_tab3[3]  # PRCS_NM is at index 3
                
                # Build INSERT-SELECT statement with AS aliases
                insert_query = f"INSERT INTO {full_table}(\n"
                insert_query += ",\n".join([f"    {col}" for col in col_names])
                insert_query += "\n)\nSELECT\n"
                
                # Add each value with AS alias
                select_parts = []
                for col_def, formatted_val in zip(COLUMN_DEFINITIONS_TAB3, formatted_values):
                    select_parts.append(f"    {formatted_val} AS {col_def['name']}")
                
                insert_query += ",\n".join(select_parts)
                insert_query += ";"
                
                # Combine DELETE and INSERT queries
                combined_query_tab3 = insert_query
                
                st.markdown("---")
                st.subheader("📋 Generated SQL Query")
                st.markdown("""
                <style>
                .stCodeBlock code {
                    white-space: pre-wrap !important;
                    word-wrap: break-word !important;
                }
                </style>
                """, unsafe_allow_html=True)
                st.code(combined_query_tab3, language="sql")
                st.download_button(
                    label="📥 Download SQL Query",
                    data=combined_query_tab3,
                    file_name=f"insert_select_PI_ATRBN_RULE_CODEGEN_{timestampPath}.sql",
                    mime="text/plain",
                    type="secondary",
                    use_container_width=True
                )
                st.success("✅ SQL query generated successfully!")
                st.session_state.query_tab3 = combined_query_tab3
                st.snow()

# TAB 4: Execute Queries
with tab4:
    st.markdown("### 🚀 Execute Queries in Snowflake")
    
    # Snowflake connection parameters
    st.markdown("#### Snowflake Connection Details")
    col1, col2 = st.columns(2)
    
    with col1:
        sf_account = st.text_input("Account", value="CARELON-EDA_NONPROD", key="sf_account")
        sf_user = st.text_input("Username", value="AN823008AD", key="sf_user")
        sf_role = st.text_input("Role", value="AN823008AD_PRIVS", key="sf_role")
    
    with col2:
        sf_warehouse = st.text_input("Warehouse", value="D01_VBC_USER_WH_L", key="sf_warehouse")
        sf_database = st.text_input("Database", value="D01_VBC", key="sf_database")
        sf_schema = st.text_input("Schema", value="VBC", key="sf_schema")
    
    st.markdown("---")
    st.markdown("#### SQL Variable Replacements")
    col1, col2 = st.columns(2)
    
    with col1:
        etl_stp_trgt_schma = st.text_input("Target Schema (etl_stp_trgt_schma)", value="D01_VBC.VBC", key="etl_schema_var")
    
    with col2:
        edl_run_id = st.text_input("EDL Run ID (edl_run_id)", value="NA", key="edl_run_id_var")
    
    st.markdown("---")
    
    # Check if queries are generated in session state
    if 'query_tab1' not in st.session_state:
        st.session_state.query_tab1 = None
    if 'query_tab2' not in st.session_state:
        st.session_state.query_tab2 = None
    if 'query_tab3' not in st.session_state:
        st.session_state.query_tab3 = None
    
    # Display combined queries
    st.markdown("#### Generated Queries")
    
    if st.session_state.query_tab1 or st.session_state.query_tab2 or st.session_state.query_tab3:
        combined_all_queries = ""
        if st.session_state.query_tab1:
            combined_all_queries += "-- PI_ATRBN_RULE Query\n"
            combined_all_queries += st.session_state.query_tab1 + "\n\n"
        if st.session_state.query_tab2:
            combined_all_queries += "-- PI_ATRBN_RULE_CNFGRN Query\n"
            combined_all_queries += st.session_state.query_tab2 + "\n\n"
        if st.session_state.query_tab3:
            combined_all_queries += "-- PI_ATRBN_RULE_CODEGEN Query\n"
            combined_all_queries += st.session_state.query_tab3
        
        st.markdown("""
        <style>
        .stCodeBlock code {
            white-space: pre-wrap !important;
            word-wrap: break-word !important;
        }
        </style>
        """, unsafe_allow_html=True)
        st.code(combined_all_queries, language="sql")
        
        # Download combined queries
        st.download_button(
            label="📥 Download Combined Queries",
            data=combined_all_queries,
            file_name=f"combined_queries_{timestampPath}.sql",
            mime="text/plain",
            type="secondary",
            use_container_width=True
        )
        
        st.markdown("---")
        
        # Execute button
        if st.button("▶️ Execute Queries in Snowflake", type="primary", use_container_width=True):
            if not all([sf_account, sf_user, sf_warehouse, sf_database, sf_schema, sf_role]):
                st.error("❌ Please fill in all Snowflake connection details!")
            else:
                try:
                    with st.spinner("Connecting to Snowflake..."):
                        conn = snowflake.connector.connect(
                            account=sf_account,
                            user=sf_user,
                            authenticator = "externalbrowser",
                            warehouse=sf_warehouse,
                            database=sf_database,
                            schema=sf_schema,
                            role=sf_role
                        )
                        cursor = conn.cursor()
                    
                    st.success("✅ Connected to Snowflake successfully!")
                    
                    # Execute queries
                    with st.spinner("Executing queries..."):
                        results = []
                        
                        if st.session_state.query_tab1:
                            st.info("Executing PI_ATRBN_RULE query...")
                            for query in st.session_state.query_tab1.split(';'):
                                if query.strip():
                                    query = query.replace("${etl_stp_trgt_schma}", etl_stp_trgt_schma).replace("${edl_run_id}", edl_run_id)
                                    cursor.execute(query)
                            st.success("✅ PI_ATRBN_RULE query executed successfully!")
                        
                        if st.session_state.query_tab2:
                            st.info("Executing PI_ATRBN_RULE_CNFGRN query...")
                            for query in st.session_state.query_tab2.split(';'):
                                if query.strip():
                                    query = query.replace("${etl_stp_trgt_schma}", etl_stp_trgt_schma).replace("${edl_run_id}", edl_run_id)
                                    cursor.execute(query)
                            st.success("✅ PI_ATRBN_RULE_CNFGRN query executed successfully!")
                        
                        if st.session_state.query_tab3:
                            st.info("Executing PI_ATRBN_RULE_CODEGEN query...")
                            for query in st.session_state.query_tab3.split(';'):
                                if query.strip():
                                    query = query.replace("${etl_stp_trgt_schma}", etl_stp_trgt_schma).replace("${edl_run_id}", edl_run_id)
                                    cursor.execute(query)
                            st.success("✅ PI_ATRBN_RULE_CODEGEN query executed successfully!")
                        
                        conn.commit()
                    
                    st.success("🎉 All queries executed successfully!")
                    
                    cursor.close()
                    conn.close()
                    
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
    else:
        st.info("ℹ️ No queries generated yet. Please generate queries in Tab 1, Tab 2, and/or Tab 3 first.")
